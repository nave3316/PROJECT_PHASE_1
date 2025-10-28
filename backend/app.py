from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename
import tempfile

from services.document_processor import DocumentProcessor
from services.translation_service import TranslationService
from services.tts_service import TTSService
from services.session_manager import SessionManager

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['AUDIO_FOLDER'] = 'audio_output'
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'

# Create directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['AUDIO_FOLDER'], exist_ok=True)

# Initialize services
document_processor = DocumentProcessor()
translation_service = TranslationService()
tts_service = TTSService()
session_manager = SessionManager()

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt', 'doc'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'services': {
            'document_processor': 'active',
            'translator': 'active',
            'tts_service': 'active'
        }
    })

@app.route('/api/upload', methods=['POST'])
def upload_document():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not supported. Use PDF, DOC, DOCX, or TXT'}), 400
        
        session_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{session_id}_{filename}")
        file.save(file_path)
        
        session_manager.create_session(session_id, {
            'filename': filename,
            'file_path': file_path,
            'upload_time': datetime.now().isoformat(),
            'status': 'uploaded'
        })
        
        return jsonify({
            'session_id': session_id,
            'filename': filename,
            'status': 'uploaded'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/extract-text', methods=['POST'])
def extract_text():
    try:
        data = request.get_json()
        session_id = data.get('session_id')
        
        if not session_id:
            return jsonify({'error': 'Session ID required'}), 400
        
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        file_path = session['file_path']
        extracted_text = document_processor.extract_text(file_path)
        
        session_manager.update_session(session_id, {
            'extracted_text': extracted_text,
            'status': 'text_extracted'
        })
        
        return jsonify({
            'session_id': session_id,
            'extracted_text': extracted_text,
            'status': 'text_extracted'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/translate', methods=['POST'])
def translate_text():
    try:
        data = request.get_json()
        session_id = data.get('session_id')
        target_language = data.get('target_language', 'es')
        
        if not session_id:
            return jsonify({'error': 'Session ID required'}), 400
        
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        extracted_text = session.get('extracted_text')
        if not extracted_text:
            return jsonify({'error': 'No text to translate'}), 400
        
        translated_text = translation_service.translate_text(extracted_text, target_language)
        
        session_manager.update_session(session_id, {
            'translated_text': translated_text,
            'target_language': target_language,
            'status': 'translated'
        })
        
        return jsonify({
            'session_id': session_id,
            'translated_text': translated_text,
            'target_language': target_language,
            'status': 'translated'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-audio', methods=['POST'])
def generate_audio():
    try:
        data = request.get_json()
        session_id = data.get('session_id')
        voice_name = data.get('voice_name', 'en-US-Wavenet-D')
        
        if not session_id:
            return jsonify({'error': 'Session ID required'}), 400
        
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        translated_text = session.get('translated_text')
        if not translated_text:
            return jsonify({'error': 'No text to convert to audio'}), 400
        
        target_language = session.get('target_language', 'en')
        audio_path = tts_service.generate_audio(translated_text, target_language, voice_name, session_id)
        
        session_manager.update_session(session_id, {
            'audio_path': audio_path,
            'voice_name': voice_name,
            'status': 'audio_generated'
        })
        
        return jsonify({
            'session_id': session_id,
            'audio_path': audio_path,
            'status': 'audio_generated'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/play-audio/<session_id>', methods=['GET'])
def play_audio(session_id):
    try:
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        audio_path = session.get('audio_path')
        if not audio_path or not os.path.exists(audio_path):
            return jsonify({'error': 'Audio file not found'}), 404
        
        return send_file(audio_path, mimetype='audio/mpeg')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download-audio/<session_id>', methods=['GET'])
def download_audio(session_id):
    try:
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        audio_path = session.get('audio_path')
        if not audio_path or not os.path.exists(audio_path):
            return jsonify({'error': 'Audio file not found'}), 404
        
        return send_file(audio_path, as_attachment=True, 
                        download_name=f"translated_audio_{session_id}.mp3")
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download-text/<session_id>', methods=['GET'])
def download_text(session_id):
    try:
        session = session_manager.get_session(session_id)
        if not session:
            return jsonify({'error': 'Session not found'}), 404
        
        translated_text = session.get('translated_text')
        if not translated_text:
            return jsonify({'error': 'No translated text available'}), 404
        
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, 
                                               suffix='.txt', encoding='utf-8')
        temp_file.write(translated_text)
        temp_file.close()
        
        return send_file(temp_file.name, as_attachment=True, 
                        download_name=f"translated_text_{session_id}.txt")
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/languages', methods=['GET'])
def get_supported_languages():
    try:
        languages = translation_service.get_supported_languages()
        return jsonify({'languages': languages})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("=" * 60)
    print("Document Translator & TTS System - Backend Server")
    print("=" * 60)
    print("Server starting on http://localhost:5000")
    print("Press CTRL+C to stop")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
