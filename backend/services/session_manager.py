import json
import os
from typing import Dict, Optional
from datetime import datetime

class SessionManager:
    def __init__(self, storage_file='sessions.json'):
        self.storage_file = storage_file
        self.sessions = self._load_sessions()
    
    def _load_sessions(self) -> Dict:
        """Load sessions from file"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_sessions(self):
        """Save sessions to file"""
        try:
            with open(self.storage_file, 'w') as f:
                json.dump(self.sessions, f, indent=2)
        except Exception as e:
            print(f"Error saving sessions: {e}")
    
    def create_session(self, session_id: str, data: Dict) -> Dict:
        """Create a new session"""
        self.sessions[session_id] = data
        self._save_sessions()
        return self.sessions[session_id]
    
    def get_session(self, session_id: str) -> Optional[Dict]:
        """Get session data"""
        return self.sessions.get(session_id)
    
    def update_session(self, session_id: str, data: Dict) -> Dict:
        """Update session data"""
        if session_id in self.sessions:
            self.sessions[session_id].update(data)
            self._save_sessions()
        return self.sessions.get(session_id)
    
    def delete_session(self, session_id: str) -> bool:
        """Delete a session"""
        if session_id in self.sessions:
            # Clean up files
            session = self.sessions[session_id]
            if 'file_path' in session and os.path.exists(session['file_path']):
                os.remove(session['file_path'])
            if 'audio_path' in session and os.path.exists(session['audio_path']):
                os.remove(session['audio_path'])
            
            del self.sessions[session_id]
            self._save_sessions()
            return True
        return False
    
    def get_all_sessions(self) -> Dict:
        """Get all sessions"""
        return self.sessions
