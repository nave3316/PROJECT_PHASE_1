import os
import logging
from gtts import gTTS
from pydub import AudioSegment

class TTSService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO)
        
        # Language code mapping for gTTS
        self.lang_map = {
            'en': 'en', 'es': 'es', 'fr': 'fr', 'de': 'de',
            'it': 'it', 'pt': 'pt', 'ru': 'ru', 'ja': 'ja',
            'ko': 'ko', 'zh-CN': 'zh-CN', 'ar': 'ar', 'hi': 'hi',
            'nl': 'nl', 'sv': 'sv', 'no': 'no', 'da': 'da',
            'fi': 'fi', 'pl': 'pl', 'tr': 'tr', 'th': 'th'
        }
    
    def generate_audio(self, text: str, language: str, voice_name: str, session_id: str) -> str:
        """Generate audio from text using Google Text-to-Speech"""
        try:
            if not text or not text.strip():
                raise ValueError("No text provided for audio generation")
            
            # Map language code
            lang_code = self.lang_map.get(language, 'en')
            
            # Create output directory
            output_dir = 'audio_output'
            os.makedirs(output_dir, exist_ok=True)
            
            # Generate audio using gTTS
            audio_path = os.path.join(output_dir, f"audio_{session_id}.mp3")
            
            # Split text into chunks if too long
            max_length = 3000
            if len(text) > max_length:
                chunks = [text[i:i+max_length] for i in range(0, len(text), max_length)]
                audio_segments = []
                
                for i, chunk in enumerate(chunks):
                    temp_path = os.path.join(output_dir, f"temp_{session_id}_{i}.mp3")
                    tts = gTTS(text=chunk, lang=lang_code, slow=False)
                    tts.save(temp_path)
                    audio_segments.append(AudioSegment.from_mp3(temp_path))
                    os.remove(temp_path)
                
                # Combine all segments
                combined = sum(audio_segments)
                combined.export(audio_path, format="mp3")
            else:
                tts = gTTS(text=text, lang=lang_code, slow=False)
                tts.save(audio_path)
            
            self.logger.info(f"Audio generated successfully: {audio_path}")
            return audio_path
        
        except Exception as e:
            self.logger.error(f"Error generating audio: {str(e)}")
            raise
