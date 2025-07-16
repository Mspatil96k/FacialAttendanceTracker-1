@echo off
REM Windows batch script to start the Facial Attendance System locally

echo ================================================
echo Facial Attendance System - Local Setup (Windows)
echo ================================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo ✅ Python is installed

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Create necessary directories
if not exist "database" mkdir database
if not exist "face_images" mkdir face_images
if not exist "exports" mkdir exports
if not exist "face_data" mkdir face_data
echo ✅ Created necessary directories

REM Check for .env file
if not exist ".env" (
    if exist ".env.example" (
        echo ⚠️  No .env file found. Copying from .env.example
        copy .env.example .env
    ) else (
        echo ⚠️  Creating basic .env file...
        echo SESSION_SECRET=facial_attendance_secret_key_2024_change_this > .env
        echo FLASK_ENV=development >> .env
        echo FLASK_DEBUG=1 >> .env
    )
)
echo ✅ Environment file ready

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r local_requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    echo Please check the error messages above
    pause
    exit /b 1
)

echo ✅ Dependencies installed successfully

REM Start the application
echo.
echo 🚀 Starting Facial Attendance System...
echo 📱 Application will be available at: http://localhost:5000
echo 🔑 Default admin credentials: admin/admin123
echo Press Ctrl+C to stop the server
echo --------------------------------------------------

python app.py

echo.
echo 👋 Server stopped
pause