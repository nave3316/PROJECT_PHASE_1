#!/usr/bin/env python3
"""
Complete Setup Script for Document Translator & TTS System
M.E CSE Project - Phase 1

This script sets up both backend and frontend automatically
"""

import os
import sys
import subprocess
import platform
import shutil

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")

def print_success(text):
    """Print success message"""
    print(f"✓ {text}")

def print_error(text):
    """Print error message"""
    print(f"✗ {text}")

def print_info(text):
    """Print info message"""
    print(f"ℹ {text}")

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    version = sys.version_info
    print_info(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error("Python 3.8 or higher is required!")
        return False
    
    print_success("Python version is compatible")
    return True

def check_node_installed():
    """Check if Node.js is installed"""
    print_header("Checking Node.js Installation")
    try:
        result = subprocess.run(['node', '--version'], 
                              capture_output=True, text=True)
        print_info(f"Node.js version: {result.stdout.strip()}")
        print_success("Node.js is installed")
        return True
    except FileNotFoundError:
        print_error("Node.js is not installed!")
        print_info("Please install Node.js from https://nodejs.org/")
        return False

def check_npm_installed():
    """Check if npm is installed"""
    try:
        result = subprocess.run(['npm', '--version'], 
                              capture_output=True, text=True)
        print_info(f"npm version: {result.stdout.strip()}")
        print_success("npm is installed")
        return True
    except FileNotFoundError:
        print_error("npm is not installed!")
        return False

def create_directories():
    """Create necessary directories"""
    print_header("Creating Directories")
    
    directories = [
        'backend/uploads',
        'backend/audio_output',
        'backend/services'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print_success(f"Created: {directory}")

def install_backend_dependencies():
    """Install Python dependencies"""
    print_header("Installing Backend Dependencies")
    
    try:
        print_info("This may take a few minutes...")
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", 
            "backend/requirements.txt"
        ])
        print_success("Backend dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install backend dependencies: {e}")
        return False

def install_frontend_dependencies():
    """Install Node.js dependencies"""
    print_header("Installing Frontend Dependencies")
    
    try:
        print_info("This may take several minutes...")
        os.chdir('frontend')
        subprocess.check_call(['npm', 'install'])
        os.chdir('..')
        print_success("Frontend dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print_error(f"Failed to install frontend dependencies: {e}")
        os.chdir('..')
        return False

def create_start_scripts():
    """Create startup scripts"""
    print_header("Creating Startup Scripts")
    
    # Backend start script
    backend_script = """#!/bin/bash
echo "Starting Document Translator & TTS Backend..."
cd backend
python app.py
"""
    
    with open('start_backend.sh', 'w') as f:
        f.write(backend_script)
    
    # Make executable on Unix systems
    if platform.system() != 'Windows':
        os.chmod('start_backend.sh', 0o755)
    
    print_success("Created: start_backend.sh")
    
    # Frontend start script
    frontend_script = """#!/bin/bash
echo "Starting Document Translator & TTS Frontend..."
cd frontend
npm start
"""
    
    with open('start_frontend.sh', 'w') as f:
        f.write(frontend_script)
    
    # Make executable on Unix systems
    if platform.system() != 'Windows':
        os.chmod('start_frontend.sh', 0o755)
    
    print_success("Created: start_frontend.sh")
    
    # Windows batch files
    if platform.system() == 'Windows':
        # Backend batch file
        backend_bat = """@echo off
echo Starting Document Translator & TTS Backend...
cd backend
python app.py
pause
"""
        with open('start_backend.bat', 'w') as f:
            f.write(backend_bat)
        print_success("Created: start_backend.bat")
        
        # Frontend batch file
        frontend_bat = """@echo off
echo Starting Document Translator & TTS Frontend...
cd frontend
npm start
pause
"""
        with open('start_frontend.bat', 'w') as f:
            f.write(frontend_bat)
        print_success("Created: start_frontend.bat")

def print_next_steps():
    """Print instructions for next steps"""
    print_header("Setup Complete! 🎉")
    
    print("""
Your Document Translator & TTS System is ready!

NEXT STEPS:

1. Start the backend server:
   - On Windows: Double-click start_backend.bat
   - On Mac/Linux: ./start_backend.sh
   - Or manually: cd backend && python app.py

2. In a new terminal, start the frontend:
   - On Windows: Double-click start_frontend.bat
   - On Mac/Linux: ./start_frontend.sh
   - Or manually: cd frontend && npm start

3. Open http://localhost:3000 in your browser

4. Upload a document and test the translation!

TROUBLESHOOTING:
- If port 5000 is busy, change it in backend/app.py
- If CORS errors occur, check flask-cors is installed
- For detailed help, see the README.md file

Enjoy your project! 🚀
""")

def main():
    """Main setup function"""
    print_header("Document Translator & TTS System - Setup")
    print_info("M.E CSE Project - Phase 1")
    
    # Check prerequisites
    if not check_python_version():
        sys.exit(1)
    
    if not check_node_installed() or not check_npm_installed():
        print_error("Please install Node.js and npm first")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    print_info("\nReady to install dependencies")
    install_backend = input("Install backend dependencies? (y/n): ").lower() == 'y'
    
    if install_backend:
        if not install_backend_dependencies():
            print_error("Backend setup incomplete")
    
    install_frontend = input("Install frontend dependencies? (y/n): ").lower() == 'y'
    
    if install_frontend:
        if not install_frontend_dependencies():
            print_error("Frontend setup incomplete")
    
    # Create startup scripts
    create_start_scripts()
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Setup failed: {e}")
        sys.exit(1)
