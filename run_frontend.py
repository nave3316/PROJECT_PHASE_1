#!/usr/bin/env python3
"""
Frontend Startup Script for Document Translator & TTS System
"""

import os
import sys
import subprocess

def install_requirements():
    """Install Node.js requirements"""
    print("Installing Node.js requirements...")
    try:
        os.chdir('frontend')
        subprocess.check_call(['npm', 'install'])
        os.chdir('..')
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing requirements: {e}")
        os.chdir('..')
        return False

def start_frontend():
    """Start React frontend server"""
    print("Starting React frontend server...")
    try:
        os.chdir('frontend')
        subprocess.run(['npm', 'start'])
    except KeyboardInterrupt:
        print("\n✓ Frontend server stopped")
    except Exception as e:
        print(f"✗ Error starting frontend: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("Document Translator & Text-to-Speech System")
    print("Frontend Server Startup")
    print("=" * 60)
    
    if not install_requirements():
        sys.exit(1)
    
    start_frontend()
