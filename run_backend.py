#!/usr/bin/env python3
"""
Backend Startup Script for Document Translator & TTS System
"""

import os
import sys
import subprocess

def install_requirements():
    """Install Python requirements"""
    print("Installing Python requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "backend/requirements.txt"])
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing requirements: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['backend/uploads', 'backend/audio_output', 'backend/services']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}")
    
    # Create __init__.py in services
    init_file = 'backend/services/__init__.py'
    if not os.path.exists(init_file):
        with open(init_file, 'w') as f:
            f.write('')

def start_server():
    """Start Flask backend server"""
    print("Starting Flask backend server...")
    try:
        os.chdir('backend')
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n✓ Server stopped")
    except Exception as e:
        print(f"✗ Error starting server: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("Document Translator & Text-to-Speech System")
    print("Backend Server Startup")
    print("=" * 60)
    
    if not install_requirements():
        sys.exit(1)
    
    create_directories()
    start_server()
