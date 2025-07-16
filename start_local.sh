#!/bin/bash
# macOS/Linux shell script to start the Facial Attendance System locally

echo "================================================"
echo "Facial Attendance System - Local Setup (macOS/Linux)"
echo "================================================"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed"
    echo "Please install Python 3.8+ from https://python.org"
    exit 1
fi

echo "✅ Python 3 is available"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Create necessary directories
mkdir -p database face_images exports face_data
echo "✅ Created necessary directories"

# Check for .env file
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        echo "⚠️  No .env file found. Copying from .env.example"
        cp .env.example .env
    else
        echo "⚠️  Creating basic .env file..."
        cat > .env << EOF
SESSION_SECRET=facial_attendance_secret_key_2024_change_this
FLASK_ENV=development
FLASK_DEBUG=1
EOF
    fi
fi
echo "✅ Environment file ready"

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📦 Installing dependencies..."
if pip install -r local_requirements.txt; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    echo "Please check the error messages above"
    exit 1
fi

# Start the application
echo ""
echo "🚀 Starting Facial Attendance System..."
echo "📱 Application will be available at: http://localhost:5000"
echo "🔑 Default admin credentials: admin/admin123"
echo "Press Ctrl+C to stop the server"
echo "--------------------------------------------------"

python3 app.py

echo ""
echo "👋 Server stopped"