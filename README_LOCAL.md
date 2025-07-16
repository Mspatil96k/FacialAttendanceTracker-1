# Facial Attendance System - Local Development

A Flask-based facial recognition attendance system that can be run locally on macOS and Windows.

## Features
- 👤 Student registration with face enrollment
- 📷 Real-time facial recognition for attendance
- 📊 Admin dashboard with statistics
- 📱 SMS notifications (Twilio integration)
- 📥 CSV export functionality
- 🗃️ SQLite database (no setup required)

## Quick Start

### Prerequisites
- Python 3.8+ installed
- VS Code (recommended)
- Webcam/camera access

### Installation

**Option 1: Automated Setup**

**macOS/Linux:**
```bash
chmod +x start_local.sh
./start_local.sh
```

**Windows:**
```bash
start_local.bat
```

**Option 2: Manual Setup**

1. **Clone/Download Project**
   ```bash
   # Download all project files to a folder
   mkdir facial-attendance-system
   cd facial-attendance-system
   ```

2. **Create Virtual Environment**
   ```bash
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   
   # Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r local_requirements.txt
   ```

4. **Create Environment File**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run Application**
   ```bash
   python app.py
   ```

6. **Access Application**
   - Open browser: http://localhost:5000
   - Login: admin/admin123

## VS Code Setup

1. **Open Project in VS Code**
   ```bash
   code .
   ```

2. **Select Python Interpreter**
   - Press `Ctrl+Shift+P` (Windows) or `Cmd+Shift+P` (macOS)
   - Type "Python: Select Interpreter"
   - Choose your virtual environment

3. **Install Recommended Extensions**
   - Python (Microsoft)
   - Python Debugger (Microsoft)
   - SQLite Viewer

4. **Debug Configuration**
   - Use `.vscode/launch.json` for debugging
   - Set breakpoints and debug step by step

## Configuration

### Environment Variables (.env)
```env
SESSION_SECRET=your_secret_key_here
TWILIO_ACCOUNT_SID=your_twilio_sid     # Optional
TWILIO_AUTH_TOKEN=your_twilio_token    # Optional  
TWILIO_PHONE_NUMBER=+1234567890        # Optional
FLASK_ENV=development
FLASK_DEBUG=1
```

### SMS Setup (Optional)
1. Create free Twilio account
2. Get Account SID, Auth Token, and Phone Number
3. Add to .env file
4. Test from admin dashboard

## Usage

### Admin Functions
1. **Login**: Use admin/admin123
2. **Register Students**: Add student info + capture face
3. **View Dashboard**: See attendance statistics
4. **Export Data**: Download CSV reports
5. **Manage Students**: View all registered students

### Student Attendance
1. Go to "Mark Attendance"
2. Allow camera access
3. Position face in camera view
4. System recognizes and marks attendance

## Project Structure
```
facial-attendance-system/
├── app.py                 # Main Flask application
├── main.py               # Application entry point
├── models.py             # Database models
├── capture_face.py       # Face capture functionality
├── mark_attendance.py    # Attendance marking
├── register_student.py   # Student registration
├── export_csv.py         # Data export
├── sms_service.py        # SMS notifications
├── database_init.py      # Database setup
├── templates/            # HTML templates
├── static/               # CSS/JS files
├── database/             # SQLite database files
├── face_images/          # Stored face images
├── exports/              # CSV export files
├── .vscode/              # VS Code configuration
├── local_requirements.txt # Python dependencies
├── .env.example          # Environment template
└── start_local.*         # Startup scripts
```

## Troubleshooting

### Common Issues

**Camera Not Working**
- Allow browser camera permissions
- Check system camera permissions
- Try different browser

**Face Recognition Not Installing**
```bash
# macOS
brew install cmake
xcode-select --install

# Windows
# Install Visual Studio Build Tools
# Or use pre-compiled wheels
```

**Port Already in Use**
```bash
# Find and kill process on port 5000
# macOS/Linux
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID_NUMBER> /F
```

**Dependencies Installation Failed**
```bash
# Upgrade pip first
pip install --upgrade pip setuptools wheel
# Then install dependencies
pip install -r local_requirements.txt
```

### Development Tips

1. **Hot Reloading**: Flask automatically reloads on file changes
2. **Database Reset**: Delete `database/students.db` to reset
3. **Face Data Cleanup**: Clear `face_images/` folder to remove faces
4. **Debugging**: Use VS Code debugger with breakpoints
5. **Logging**: Check console for detailed error messages

## Security Notes

1. Change default admin password in production
2. Use strong SESSION_SECRET
3. Keep Twilio credentials secure
4. Regular database backups
5. Update dependencies regularly

## Support

- Check `LOCAL_SETUP_GUIDE.md` for detailed setup instructions
- Review troubleshooting section above
- Check Flask and face_recognition documentation
- Ensure camera permissions are granted