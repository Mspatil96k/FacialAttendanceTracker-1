# Local Development Setup Guide
Complete guide to run the Facial Attendance System on your local machine (macOS/Windows)

## Prerequisites

### 1. Install Python 3.11+
**macOS:**
```bash
# Using Homebrew (recommended)
brew install python@3.11

# Or download from python.org
# https://www.python.org/downloads/
```

**Windows:**
```bash
# Download Python from python.org
# https://www.python.org/downloads/
# Make sure to check "Add Python to PATH" during installation
```

### 2. Install Git
**macOS:**
```bash
# Using Homebrew
brew install git

# Or install Xcode Command Line Tools
xcode-select --install
```

**Windows:**
```bash
# Download Git from git-scm.com
# https://git-scm.com/download/win
```

### 3. Install VS Code
Download and install from: https://code.visualstudio.com/

#### Recommended VS Code Extensions:
- Python (Microsoft)
- Python Debugger (Microsoft)
- SQLite Viewer
- Better Comments

## Project Setup

### 1. Download Project Files
Create a new folder and copy all project files:

```bash
mkdir facial-attendance-system
cd facial-attendance-system
```

Copy these files to your project folder:
- `app.py`
- `main.py`
- `models.py`
- `capture_face.py`
- `mark_attendance.py`
- `register_student.py`
- `export_csv.py`
- `sms_service.py`
- `database_init.py`
- `templates/` folder (with all HTML files)
- `static/` folder (with CSS/JS files)
- `requirements.txt` (we'll create this)

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

Create `requirements.txt`:
```txt
flask==3.0.0
opencv-python==4.8.1.78
face-recognition==1.3.0
pillow==10.1.0
numpy==1.24.3
twilio==8.10.0
gunicorn==21.2.0
```

Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Additional System Dependencies

**macOS:**
```bash
# Install cmake and dlib dependencies
brew install cmake
brew install dlib
```

**Windows:**
```bash
# Install Visual Studio Build Tools
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
# Or install Visual Studio Community with C++ workload

# Alternative: Install pre-compiled wheels
pip install cmake
pip install dlib
```

### 5. Environment Variables Setup

Create `.env` file in project root:
```env
# Session Secret (generate a random string)
SESSION_SECRET=your_super_secret_key_here_change_this

# Twilio Configuration (optional - for SMS functionality)
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=+1234567890

# Database (SQLite - no setup needed)
# Face recognition confidence threshold
FACE_CONFIDENCE_THRESHOLD=0.6
```

### 6. Install python-dotenv
```bash
pip install python-dotenv
```

Update `app.py` to load environment variables:
```python
# Add at the top of app.py
from dotenv import load_dotenv
load_dotenv()
```

## Running the Application

### 1. Open in VS Code
```bash
code .
```

### 2. Select Python Interpreter
- Press `Ctrl+Shift+P` (Windows) or `Cmd+Shift+P` (macOS)
- Type "Python: Select Interpreter"
- Choose the virtual environment interpreter (`venv/bin/python` or `venv\Scripts\python.exe`)

### 3. Create Folder Structure
```bash
mkdir database
mkdir face_images
mkdir exports
```

### 4. Run the Application

**Option 1: Using Flask development server**
```bash
python app.py
```

**Option 2: Using Gunicorn (production-like)**
```bash
gunicorn --bind 127.0.0.1:5000 --reload main:app
```

**Option 3: Using VS Code debugger**
Create `.vscode/launch.json`:
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Flask",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/app.py",
            "env": {
                "FLASK_ENV": "development",
                "FLASK_DEBUG": "1"
            },
            "args": [],
            "jinja": true,
            "justMyCode": true
        }
    ]
}
```

### 5. Access the Application
Open your browser and go to: http://localhost:5000

Default admin credentials:
- Username: `admin`
- Password: `admin123`

## Camera Setup

### macOS Camera Permissions
1. System Preferences → Security & Privacy → Camera
2. Allow Terminal/VS Code to access camera
3. Allow your browser to access camera when prompted

### Windows Camera Permissions
1. Settings → Privacy → Camera
2. Allow apps to access camera
3. Allow your browser to access camera when prompted

## Database Setup

The application uses SQLite database which will be created automatically in the `database/` folder when you first run the app.

### Viewing Database (Optional)
Install SQLite browser:
**macOS:**
```bash
brew install --cask db-browser-for-sqlite
```

**Windows:**
Download from: https://sqlitebrowser.org/

## Troubleshooting

### Common Issues

**1. Face Recognition Installation Issues**
```bash
# macOS: Install Xcode Command Line Tools
xcode-select --install

# Windows: Install Visual Studio Build Tools
# Or try pre-compiled wheels:
pip install --upgrade setuptools wheel
pip install cmake
pip install dlib
pip install face-recognition
```

**2. OpenCV Issues**
```bash
# If camera doesn't work
pip uninstall opencv-python
pip install opencv-python-headless
```

**3. Permission Denied Errors**
```bash
# macOS/Linux: Fix permissions
chmod +x app.py
sudo chown -R $(whoami) .
```

**4. Port Already in Use**
```bash
# Find and kill process using port 5000
# macOS/Linux:
lsof -ti:5000 | xargs kill -9

# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

### Development Tips

**1. Hot Reloading**
Flask automatically reloads when you save files in debug mode.

**2. Database Reset**
Delete `database/students.db` to reset all data.

**3. Face Image Cleanup**
Delete contents of `face_images/` folder to remove stored face data.

**4. Log Debugging**
Check console output for detailed error messages and API logs.

## VS Code Debugging

### 1. Set Breakpoints
Click on line numbers to set breakpoints in Python files.

### 2. Debug Configuration
Use the debug configuration in `.vscode/launch.json` to debug step by step.

### 3. Variable Inspector
View variables in the debug panel when stopped at breakpoints.

### 4. Integrated Terminal
Use VS Code's integrated terminal for running commands.

## Testing the Features

### 1. Student Registration
1. Login to admin dashboard
2. Click "Register Student"
3. Fill student details
4. Capture face using camera

### 2. Attendance Marking
1. Go to "Mark Attendance"
2. Allow camera access
3. Position face in camera view
4. System will recognize and mark attendance

### 3. SMS Testing (Optional)
1. Set up Twilio account (free tier available)
2. Add credentials to `.env` file
3. Test SMS from dashboard

### 4. Data Export
1. Go to admin dashboard
2. Click "Export Data"
3. Download CSV reports

## Production Deployment

For production deployment, consider:
1. Use a proper web server (Nginx + Gunicorn)
2. Use PostgreSQL instead of SQLite
3. Set up SSL certificates
4. Configure proper logging
5. Set up monitoring

## Security Notes

1. Change default admin password
2. Use strong SESSION_SECRET
3. Keep Twilio credentials secure
4. Regularly backup database
5. Update dependencies regularly

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review VS Code Python documentation
3. Check Flask documentation
4. Review face_recognition library docs