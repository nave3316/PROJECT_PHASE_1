import React, { useState, useRef } from 'react';
import { Upload, FileText, Globe, Volume2, Download, Loader, CheckCircle, XCircle, Play, Pause } from 'lucide-react';

export default function App() {
  const [file, setFile] = useState(null);
  const [sessionId, setSessionId] = useState(null);
  const [extractedText, setExtractedText] = useState('');
  const [translatedText, setTranslatedText] = useState('');
  const [targetLanguage, setTargetLanguage] = useState('es');
  const [status, setStatus] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [audioUrl, setAudioUrl] = useState(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const audioRef = useRef(null);
  const fileInputRef = useRef(null);

  const API_BASE = 'http://localhost:5000/api';

  const languages = [
    { code: 'es', name: 'Spanish' },
    { code: 'fr', name: 'French' },
    { code: 'de', name: 'German' },
    { code: 'it', name: 'Italian' },
    { code: 'pt', name: 'Portuguese' },
    { code: 'ru', name: 'Russian' },
    { code: 'ja', name: 'Japanese' },
    { code: 'ko', name: 'Korean' },
    { code: 'zh-CN', name: 'Chinese' },
    { code: 'ar', name: 'Arabic' },
    { code: 'hi', name: 'Hindi' },
    { code: 'nl', name: 'Dutch' },
    { code: 'tr', name: 'Turkish' },
    { code: 'th', name: 'Thai' }
  ];

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'text/plain', 'application/msword'];
      if (validTypes.includes(selectedFile.type) || selectedFile.name.endsWith('.txt')) {
        setFile(selectedFile);
        setError('');
        setExtractedText('');
        setTranslatedText('');
        setAudioUrl(null);
      } else {
        setError('Please upload a PDF, Word document, or text file');
        setFile(null);
      }
    }
  };

  const uploadFile = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError('');
    setStatus('Uploading file...');

    try {
      const formData = new FormData();
      formData.append('file', file);

      const response = await fetch(`${API_BASE}/upload`, {
        method: 'POST',
        body: formData
      });

      const data = await response.json();
      
      if (response.ok) {
        setSessionId(data.session_id);
        setStatus('File uploaded successfully');
        await extractText(data.session_id);
      } else {
        setError(data.error || 'Upload failed');
        setStatus('');
      }
    } catch (err) {
      setError('Failed to upload file. Make sure backend server is running on port 5000.');
      setStatus('');
    } finally {
      setLoading(false);
    }
  };

  const extractText = async (sid) => {
    setLoading(true);
    setStatus('Extracting text from document...');

    try {
      const response = await fetch(`${API_BASE}/extract-text`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id: sid })
      });

      const data = await response.json();
      
      if (response.ok) {
        setExtractedText(data.extracted_text);
        setStatus('Text extracted successfully');
      } else {
        setError(data.error || 'Text extraction failed');
        setStatus('');
      }
    } catch (err) {
      setError('Failed to extract text');
      setStatus('');
    } finally {
      setLoading(false);
    }
  };

  const translateText = async () => {
    if (!sessionId || !extractedText) {
      setError('Please upload and extract text first');
      return;
    }

    setLoading(true);
    setError('');
    setStatus('Translating text...');

    try {
      const response = await fetch(`${API_BASE}/translate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          session_id: sessionId,
          target_language: targetLanguage 
        })
      });

      const data = await response.json();
      
      if (response.ok) {
        setTranslatedText(data.translated_text);
        setStatus('Translation completed successfully');
      } else {
        setError(data.error || 'Translation failed');
        setStatus('');
      }
    } catch (err) {
      setError('Failed to translate text');
      setStatus('');
    } finally {
      setLoading(false);
    }
  };

  const generateAudio = async () => {
    if (!sessionId || !translatedText) {
      setError('Please translate text first');
      return;
    }

    setLoading(true);
    setError('');
    setStatus('Generating audio...');

    try {
      const response = await fetch(`${API_BASE}/generate-audio`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          session_id: sessionId,
          voice_name: `${targetLanguage}-Wavenet-A`
        })
      });

      const data = await response.json();
      
      if (response.ok) {
        setAudioUrl(`${API_BASE}/play-audio/${sessionId}`);
        setStatus('Audio generated successfully');
      } else {
        setError(data.error || 'Audio generation failed');
        setStatus('');
      }
    } catch (err) {
      setError('Failed to generate audio');
      setStatus('');
    } finally {
      setLoading(false);
    }
  };

  const togglePlayPause = () => {
    if (audioRef.current) {
      if (isPlaying) {
        audioRef.current.pause();
      } else {
        audioRef.current.play();
      }
      setIsPlaying(!isPlaying);
    }
  };

  const downloadAudio = () => {
    if (sessionId) {
      window.open(`${API_BASE}/download-audio/${sessionId}`, '_blank');
    }
  };

  const downloadText = () => {
    if (sessionId) {
      window.open(`${API_BASE}/download-text/${sessionId}`, '_blank');
    }
  };

  const resetAll = () => {
    setFile(null);
    setSessionId(null);
    setExtractedText('');
    setTranslatedText('');
    setAudioUrl(null);
    setStatus('');
    setError('');
    setIsPlaying(false);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Document Translator & Text-to-Speech System
          </h1>
          <p className="text-gray-600">
            Using Machine Learning and AI | M.E CSE Project
          </p>
        </div>

        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Left Column - Upload & Controls */}
          <div className="space-y-6">
            {/* Upload Section */}
            <div className="bg-white rounded-lg shadow-lg p-6">
              <div className="flex items-center mb-4">
                <Upload className="w-6 h-6 text-blue-600 mr-2" />
                <h2 className="text-xl font-semibold text-gray-800">Upload Document</h2>
              </div>
              
              <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center hover:border-blue-500 transition-colors">
                <input
                  ref={fileInputRef}
                  type="file"
                  onChange={handleFileChange}
                  accept=".pdf,.doc,.docx,.txt"
                  className="hidden"
                  id="fileInput"
                />
                <label htmlFor="fileInput" className="cursor-pointer">
                  <FileText className="w-12 h-12 text-gray-400 mx-auto mb-3" />
                  <p className="text-gray-600 mb-2">
                    {file ? file.name : 'Click to upload or drag and drop'}
                  </p>
                  <p className="text-sm text-gray-500">
                    PDF, Word, or Text files (Max 50MB)
                  </p>
                </label>
              </div>

              <button
                onClick={uploadFile}
                disabled={!file || loading}
                className="w-full mt-4 bg-blue-600 text-white py-3 rounded-lg font-semibold hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors flex items-center justify-center"
              >
                {loading && status.includes('Uploading') ? (
                  <Loader className="w-5 h-5 animate-spin mr-2" />
                ) : (
                  <Upload className="w-5 h-5 mr-2" />
                )}
                Upload & Extract Text
              </button>
            </div>

            {/* Language Selection */}
            <div className="bg-white rounded-lg shadow-lg p-6">
              <div className="flex items-center mb-4">
                <Globe className="w-6 h-6 text-green-600 mr-2" />
                <h2 className="text-xl font-semibold text-gray-800">Select Target Language</h2>
              </div>
              
              <select
                value={targetLanguage}
                onChange={(e) => setTargetLanguage(e.target.value)}
                className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
              >
                {languages.map(lang => (
                  <option key={lang.code} value={lang.code}>
                    {lang.name}
                  </option>
                ))}
              </select>

              <button
                onClick={translateText}
                disabled={!extractedText || loading}
                className="w-full mt-4 bg-green-600 text-white py-3 rounded-lg font-semibold hover:bg-green-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors flex items-center justify-center"
              >
                {loading && status.includes('Translating') ? (
                  <Loader className="w-5 h-5 animate-spin mr-2" />
                ) : (
                  <Globe className="w-5 h-5 mr-2" />
                )}
                Translate Document
              </button>
            </div>

            {/* Audio Generation */}
            <div className="bg-white rounded-lg shadow-lg p-6">
              <div className="flex items-center mb-4">
                <Volume2 className="w-6 h-6 text-purple-600 mr-2" />
                <h2 className="text-xl font-semibold text-gray-800">Generate Audio</h2>
              </div>

              <button
                onClick={generateAudio}
                disabled={!translatedText || loading}
                className="w-full bg-purple-600 text-white py-3 rounded-lg font-semibold hover:bg-purple-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors flex items-center justify-center"
              >
                {loading && status.includes('Generating') ? (
                  <Loader className="w-5 h-5 animate-spin mr-2" />
                ) : (
                  <Volume2 className="w-5 h-5 mr-2" />
                )}
                Generate Speech
              </button>

              {audioUrl && (
                <div className="mt-4 space-y-3">
                  <audio
                    ref={audioRef}
                    src={audioUrl}
                    onEnded={() => setIsPlaying(false)}
                    className="hidden"
                  />
                  <button
                    onClick={togglePlayPause}
                    className="w-full bg-indigo-600 text-white py-3 rounded-lg font-semibold hover:bg-indigo-700 transition-colors flex items-center justify-center"
                  >
                    {isPlaying ? (
                      <Pause className="w-5 h-5 mr-2" />
                    ) : (
                      <Play className="w-5 h-5 mr-2" />
                    )}
                    {isPlaying ? 'Pause Audio' : 'Play Audio'}
                  </button>
                  
                  <div className="grid grid-cols-2 gap-3">
                    <button
                      onClick={downloadAudio}
                      className="bg-gray-700 text-white py-2 rounded-lg font-semibold hover:bg-gray-800 transition-colors flex items-center justify-center"
                    >
                      <Download className="w-4 h-4 mr-2" />
                      Audio
                    </button>
                    <button
                      onClick={downloadText}
                      className="bg-gray-700 text-white py-2 rounded-lg font-semibold hover:bg-gray-800 transition-colors flex items-center justify-center"
                    >
                      <Download className="w-4 h-4 mr-2" />
                      Text
                    </button>
                  </div>
                </div>
              )}
            </div>

            {/* Reset Button */}
            <button
              onClick={resetAll}
              className="w-full bg-red-600 text-white py-3 rounded-lg font-semibold hover:bg-red-700 transition-colors"
            >
              Reset All
            </button>
          </div>

          {/* Right Column - Text Display */}
          <div className="space-y-6">
            {/* Status Messages */}
            {status && (
              <div className="bg-green-50 border border-green-200 rounded-lg p-4 flex items-center">
                <CheckCircle className="w-5 h-5 text-green-600 mr-2 flex-shrink-0" />
                <p className="text-green-800">{status}</p>
              </div>
            )}

            {error && (
              <div className="bg-red-50 border border-red-200 rounded-lg p-4 flex items-center">
                <XCircle className="w-5 h-5 text-red-600 mr-2 flex-shrink-0" />
                <p className="text-red-800">{error}</p>
              </div>
            )}

            {/* Extracted Text */}
            {extractedText && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-800 mb-3">
                  Extracted Text
                </h3>
                <div className="bg-gray-50 rounded-lg p-4 max-h-64 overflow-y-auto">
                  <p className="text-gray-700 whitespace-pre-wrap">{extractedText}</p>
                </div>
              </div>
            )}

            {/* Translated Text */}
            {translatedText && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-800 mb-3">
                  Translated Text ({languages.find(l => l.code === targetLanguage)?.name})
                </h3>
                <div className="bg-gray-50 rounded-lg p-4 max-h-64 overflow-y-auto">
                  <p className="text-gray-700 whitespace-pre-wrap">{translatedText}</p>
                </div>
              </div>
            )}

            {/* Instructions */}
            {!extractedText && !translatedText && (
              <div className="bg-white rounded-lg shadow-lg p-6">
                <h3 className="text-lg font-semibold text-gray-800 mb-3">
                  How to Use
                </h3>
                <ol className="space-y-2 text-gray-700">
                  <li className="flex items-start">
                    <span className="font-semibold mr-2">1.</span>
                    <span>Upload a PDF, Word document, or text file</span>
                  </li>
                  <li className="flex items-start">
                    <span className="font-semibold mr-2">2.</span>
                    <span>System will automatically extract text from the document</span>
                  </li>
                  <li className="flex items-start">
                    <span className="font-semibold mr-2">3.</span>
                    <span>Select your target language and translate</span>
                  </li>
                  <li className="flex items-start">
                    <span className="font-semibold mr-2">4.</span>
                    <span>Generate audio in the translated language</span>
                  </li>
                  <li className="flex items-start">
                    <span className="font-semibold mr-2">5.</span>
                    <span>Play, download audio or text files</span>
                  </li>
                </ol>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
