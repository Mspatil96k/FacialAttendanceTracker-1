#!/usr/bin/env python3
"""
Local development startup script for Facial Attendance System
Handles environment setup and starts the Flask development server
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def create_directories():
    """Create necessary directories for the application"""
    directories = ['database', 'face_images', 'exports', 'face_data']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")

def check_env_file():
    """Check if .env file exists, create from example if not"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            print("⚠️  No .env file found. Please copy .env.example to .env and update with your values")
            print("Run: cp .env.example .env")
        else:
            print("⚠️  No .env file found. Creating basic .env file...")
            with open('.env', 'w') as f:
                f.write("SESSION_SECRET=facial_attendance_secret_key_2024_change_this\n")
                f.write("FLASK_ENV=development\n")
                f.write("FLASK_DEBUG=1\n")
            print("✅ Created basic .env file")
    else:
        print("✅ .env file found")

def install_dependencies():
    """Install Python dependencies"""
    try:
        print("📦 Installing dependencies...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'local_requirements.txt'])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        print("Try running manually: pip install -r local_requirements.txt")
        return False

def start_application():
    """Start the Flask application"""
    print("🚀 Starting Facial Attendance System...")
    print("📱 Application will be available at: http://localhost:5000")
    print("🔑 Default admin credentials: admin/admin123")
    print("Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Import and run the app
        from app import app
        app.run(host='0.0.0.0', port=5000, debug=True)
    except ImportError as e:
        print(f"❌ Failed to import app: {e}")
        print("Make sure all dependencies are installed")
    except KeyboardInterrupt:
        print("\n👋 Server stopped")

def main():
    """Main startup function"""
    print("🏫 Facial Attendance System - Local Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create necessary directories
    create_directories()
    
    # Check environment file
    check_env_file()
    
    # Install dependencies
    if '--skip-install' not in sys.argv:
        if not install_dependencies():
            response = input("Dependencies failed to install. Continue anyway? (y/N): ")
            if response.lower() != 'y':
                sys.exit(1)
    
    # Start the application
    start_application()

if __name__ == '__main__':
    main()