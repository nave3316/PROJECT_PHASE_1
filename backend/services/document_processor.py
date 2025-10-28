import os
import logging
from typing import Optional
import PyPDF2
import docx
import textract

class DocumentProcessor:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(level=logging.INFO)
    
    def extract_text(self, file_path: str) -> str:
        """Extract text from various document formats"""
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            
            file_ext = os.path.splitext(file_path)[1].lower()
            
            if file_ext == '.pdf':
                return self._extract_from_pdf(file_path)
            elif file_ext in ['.docx', '.doc']:
                return self._extract_from_word(file_path)
            elif file_ext == '.txt':
                return self._extract_from_text(file_path)
            else:
                raise ValueError(f"Unsupported file format: {file_ext}")
        
        except Exception as e:
            self.logger.error(f"Text extraction error: {str(e)}")
            raise
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF"""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            
            if not text.strip():
                # Fallback to textract for scanned PDFs
                text = textract.process(file_path).decode('utf-8')
            
            return text.strip()
        except Exception as e:
            self.logger.error(f"PDF extraction error: {str(e)}")
            raise
    
    def _extract_from_word(self, file_path: str) -> str:
        """Extract text from Word documents"""
        try:
            if file_path.endswith('.docx'):
                doc = docx.Document(file_path)
                text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            else:
                # For .doc files, use textract
                text = textract.process(file_path).decode('utf-8')
            
            return text.strip()
        except Exception as e:
            self.logger.error(f"Word extraction error: {str(e)}")
            raise
    
    def _extract_from_text(self, file_path: str) -> str:
        """Extract text from plain text files"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
            return text.strip()
        except UnicodeDecodeError:
            # Try different encodings
            encodings = ['latin-1', 'cp1252', 'iso-8859-1']
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as file:
                        text = file.read()
                    return text.strip()
                except:
                    continue
            raise ValueError("Could not decode text file")
