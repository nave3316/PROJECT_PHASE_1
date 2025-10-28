# Document Translator & Text-to-Speech System

**M.E CSE Project - Phase 1**

A professional machine learning-based system that converts documents (PDF, Word, Text) into multiple languages and generates high-quality audio output using AI-powered Text-to-Speech technology.

## 🎯 Features

- ✅ **Multi-format Document Support**: PDF, DOCX, DOC, TXT
- ✅ **Text Extraction**: Advanced OCR and text extraction using PyPDF2, python-docx, textract
- ✅ **Multi-language Translation**: 14+ languages using Google Translate API
- ✅ **Text-to-Speech**: High-quality audio generation using gTTS
- ✅ **Session Management**: Track and manage multiple document sessions
- ✅ **Download Options**: Download translated text and audio files
- ✅ **Professional UI**: Modern, responsive React interface with Tailwind CSS
- ✅ **Real-time Processing**: Live status updates and error handling

## 📁 Project Structure

```
document-translator-tts/
│
├── backend/
│   ├── app.py                      # Main Flask application
│   ├── requirements.txt            # Python dependencies
│   ├── run_backend.py              # Backend startup script
│   ├── sessions.json               # Session storage (auto-generated)
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── document_processor.py   # Document text extraction
│   │   ├── translation_service.py  # Translation logic
│   │   ├── tts_service.py          # Text-to-Speech generation
│   │   └── session_manager.py      # Session management
│   │
│   ├── uploads/                    # Uploaded documents (auto-generated)
│   └── audio_output/               # Generated audio files (auto-generated)
│
├── frontend/
│   ├── public/
│   │   └── index.html              # HTML template
│   │
│   ├── src/
│   │   ├── App.js                  # Main React component
│   │   ├── index.js                # React entry point
│   │   └── index.css               # Global styles
│   │
│   ├── package.json                # Node dependencies
│   └── .gitignore                  # Git ignore rules
│
└── README.md                       # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ - [Download Python](https://python.org)
- Node.js 16+ - [Download Node.js](https://nodejs.org)
- pip (Python package manager)
- npm (Node package manager)

### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Start the backend server
python app.py
```

### Frontend Setup
```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install Node dependencies
npm install

# Start the frontend development server
npm start
```

### Access the Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

## 📦 Dependencies

### Backend (Python)
- **Flask==2.3.3** - Web framework
- **flask-cors==4.0.0** - CORS support
- **PyPDF2==3.0.1** - PDF text extraction
- **python-docx==0.8.11** - Word document processing
- **textract==1.6.5** - Advanced text extraction
- **gtts==2.3.2** - Google Text-to-Speech
- **pydub==0.25.1** - Audio processing
- **deep-translator==1.11.4** - Translation service
- **langdetect==1.0.9** - Language detection
- **werkzeug==2.3.7** - WSGI utilities

### Frontend (React)
- **react==18.2.0** - UI library
- **react-dom==18.2.0** - React DOM rendering
- **react-scripts==5.0.1** - Build scripts
- **lucide-react==0.263.1** - Icon library
- **axios==1.6.0** - HTTP client

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/health` | GET | Server status and service availability |
| `/api/upload` | POST | Upload document file |
| `/api/extract-text` | POST | Extract text from uploaded document |
| `/api/translate` | POST | Translate extracted text |
| `/api/generate-audio` | POST | Generate audio from translated text |
| `/api/play-audio/<session_id>` | GET | Stream audio file |
| `/api/download-audio/<session_id>` | GET | Download audio file |
| `/api/download-text/<session_id>` | GET | Download translated text file |
| `/api/languages` | GET | Get supported languages |

## 🌍 Supported Languages

| Language | Code | TTS Support |
|----------|------|-------------|
| English | en | ✅ |
| Spanish | es | ✅ |
| French | fr | ✅ |
| German | de | ✅ |
| Italian | it | ✅ |
| Portuguese | pt | ✅ |
| Russian | ru | ✅ |
| Japanese | ja | ✅ |
| Korean | ko | ✅ |
| Chinese | zh-CN | ✅ |
| Arabic | ar | ✅ |
| Hindi | hi | ✅ |
| Dutch | nl | ✅ |
| Turkish | tr | ✅ |
| Thai | th | ✅ |

## 🔍 How It Works

1. **Document Upload & Processing**
   - User uploads file → Backend validates → Saves to uploads/ → Creates session

2. **Text Extraction**
   - File type detected → Appropriate extractor used:
     - PDF: PyPDF2 + textract (for scanned PDFs)
     - DOCX: python-docx
     - DOC: textract
     - TXT: Direct read

3. **Translation**
   - Extracted text → deep-translator (Google Translate) → Translated text
   - Auto-detects source language
   - Splits long text into chunks
   - Handles multiple paragraphs

4. **Audio Generation**
   - Translated text → gTTS (Google Text-to-Speech) → MP3 audio
   - Language-specific voice selection
   - Chunks text if over 3000 characters
   - Combines audio segments with pydub

## 🧪 Testing

### Test Files to Try
- PDF: Any text-based PDF document
- Word: .docx or .doc files
- Text: Plain .txt files
- Languages: Test with different target languages

### Sample Test Flow
1. Upload a sample English PDF
2. Extract text (should show content)
3. Select Spanish as target language
4. Translate (should show Spanish text)
5. Generate audio (should create playable MP3)
6. Download both text and audio files

## 🐛 Troubleshooting

### Backend Issues
**Problem**: Module not found error
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Problem**: Port 5000 already in use
```bash
# Solution: Change port in app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

**Problem**: Permission denied on file upload
```bash
# Solution: Check directory permissions
chmod 755 uploads audio_output
```

### Frontend Issues
**Problem**: npm install fails
```bash
# Solution: Clear npm cache
npm cache clean --force
npm install
```

**Problem**: CORS errors
```bash
# Solution: Ensure flask-cors is installed
pip install flask-cors
# Check CORS(app) is in app.py
```

**Problem**: Can't connect to backend
```bash
# Solution: Verify backend is running
# Check http://localhost:5000/api/health
```

## 🎓 Academic Integration

### Project Report Sections
- **Abstract**: Multi-language document processing system
- **Introduction**: Problem statement, objectives
- **Literature Review**: Existing TTS and translation systems
- **Methodology**:
  - Document processing algorithms
  - Translation API integration
  - TTS implementation
- **System Design**: Architecture diagrams, data flow
- **Implementation**: Technologies used, code structure
- **Results**: Testing outcomes, performance metrics
- **Conclusion**: Achievements, limitations, future work

### Key Technologies for Report
- **Machine Learning**: Google Translate uses neural networks
- **Natural Language Processing**: Text extraction and processing
- **Speech Synthesis**: gTTS uses WaveNet technology
- **Web Technologies**: React (frontend), Flask (backend)
- **API Integration**: RESTful API design

## 📈 Future Enhancements (Phase 2+)

### ✨ Advanced Features:
- Real-time translation
- Batch file processing
- Custom voice training
- OCR for scanned documents

### 🔐 Security:
- User authentication
- Encrypted file storage
- API rate limiting

### 📊 Analytics:
- Usage statistics
- Translation accuracy metrics
- Audio quality analysis

### 🌟 UI/UX:
- Dark mode
- Mobile app version
- Drag-and-drop interface
- Progress bars

### 🚀 Performance:
- Caching mechanism
- Parallel processing
- CDN for audio delivery

## 📝 License & Credits

**Project**: Document Translator & TTS System  
**Type**: M.E CSE Academic Project  
**Phase**: 1 (Core Implementation)  
**Technologies**: Python, React, Flask, Google APIs

### Libraries Used
- Flask & Flask-CORS
- PyPDF2, python-docx, textract
- gTTS (Google Text-to-Speech)
- deep-translator
- React, Lucide React icons
- Tailwind CSS

## ✅ Project Checklist

- [x] Backend API implementation
- [x] Document processing (PDF, DOCX, TXT)
- [x] Multi-language translation
- [x] Text-to-Speech generation
- [x] Session management
- [x] Frontend UI with React
- [x] File upload/download
- [x] Audio playback
- [x] Error handling
- [x] Professional documentation

## 🎉 Getting Started - Quick Start

```bash
# 1. Setup backend
cd backend
pip install -r requirements.txt
python app.py

# 2. In new terminal, setup frontend
cd frontend
npm install
npm start

# 3. Open http://localhost:3000
# 4. Upload a document and test!
```

**That's it! Your Document Translator & TTS system is ready! 🚀**
