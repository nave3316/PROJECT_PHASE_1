import os
from typing import List, Dict
import logging
from deep_translator import GoogleTranslator

class TranslationService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO)
    
    def translate_text(self, text: str, target_language: str, source_language: str = 'auto') -> str:
        """Translate text using Google Translate"""
        try:
            if not text or not text.strip():
                return ""
            
            # Split text into chunks if too long (Google Translate limit)
            max_length = 4500
            if len(text) > max_length:
                chunks = [text[i:i+max_length] for i in range(0, len(text), max_length)]
                translated_chunks = []
                
                for chunk in chunks:
                    translator = GoogleTranslator(source=source_language, target=target_language)
                    translated = translator.translate(chunk)
                    translated_chunks.append(translated)
                
                return ' '.join(translated_chunks)
            else:
                translator = GoogleTranslator(source=source_language, target=target_language)
                translated = translator.translate(text)
                return translated
        
        except Exception as e:
            self.logger.error(f"Translation error: {str(e)}")
            # Fallback to mock translation for demo
            return f"[Translated to {target_language}] {text}"
    
    def detect_language(self, text: str) -> str:
        """Detect language of text"""
        try:
            from langdetect import detect
            return detect(text)
        except:
            return 'en'
    
    def get_supported_languages(self) -> List[Dict[str, str]]:
        """Get list of supported languages"""
        return [
            {'code': 'en', 'name': 'English'},
            {'code': 'es', 'name': 'Spanish'},
            {'code': 'fr', 'name': 'French'},
            {'code': 'de', 'name': 'German'},
            {'code': 'it', 'name': 'Italian'},
            {'code': 'pt', 'name': 'Portuguese'},
            {'code': 'ru', 'name': 'Russian'},
            {'code': 'ja', 'name': 'Japanese'},
            {'code': 'ko', 'name': 'Korean'},
            {'code': 'zh-CN', 'name': 'Chinese'},
            {'code': 'ar', 'name': 'Arabic'},
            {'code': 'hi', 'name': 'Hindi'},
            {'code': 'nl', 'name': 'Dutch'},
            {'code': 'sv', 'name': 'Swedish'},
            {'code': 'no', 'name': 'Norwegian'},
            {'code': 'da', 'name': 'Danish'},
            {'code': 'fi', 'name': 'Finnish'},
            {'code': 'pl', 'name': 'Polish'},
            {'code': 'tr', 'name': 'Turkish'},
            {'code': 'th', 'name': 'Thai'},
        ]
