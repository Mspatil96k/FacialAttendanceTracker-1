# Facial Attendance System

## Overview

This is a web-based facial attendance system built with Flask that allows administrators to register students, capture their face encodings, and mark attendance through facial recognition. The system includes an admin dashboard, student management, and attendance tracking with CSV export capabilities.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Database**: SQLite3 for data persistence
- **Face Recognition**: face_recognition library with OpenCV for image processing
- **Authentication**: Session-based admin authentication with password hashing

### Frontend Architecture
- **Template Engine**: Jinja2 (Flask's default)
- **UI Framework**: Bootstrap 5 with dark theme
- **Icons**: Font Awesome 6
- **Real-time Features**: JavaScript with WebRTC for camera access

### Modular Design
The application follows a modular architecture with separate modules for:
- Database operations (`models.py`)
- Student registration (`register_student.py`)
- Face capture and recognition (`capture_face.py`)
- Attendance marking (`mark_attendance.py`)
- CSV export functionality (`export_csv.py`)
- SMS notifications (`sms_service.py`)

## Key Components

### 1. Student Management
- **Registration**: Create new student records with personal information
- **Face Enrollment**: Capture and store face encodings using face_recognition library
- **Student Listing**: View all registered students with their enrollment status

### 2. Attendance System
- **Face Recognition**: Real-time facial recognition for attendance marking
- **Attendance Tracking**: Store attendance records with timestamps
- **Dashboard**: View attendance statistics and daily summaries

### 3. Admin Panel
- **Authentication**: Secure login system for administrators
- **Dashboard**: Overview of system statistics and recent activity
- **Student Management**: Add, view, and manage student records

### 4. Export & Reporting
- **CSV Export**: Generate attendance reports in CSV format
- **Date Filtering**: Export records for specific date ranges

### 5. Notification System
- **SMS Integration**: Twilio SMS notifications for attendance marking
- **Free Plan Support**: Optimized for Twilio's free plan with proper error handling
- **Verified Numbers**: Supports Twilio's free plan limitation requiring verified phone numbers
- **SMS Testing**: Built-in SMS test functionality in admin dashboard

## Data Flow

### Student Registration Flow
1. Admin enters student information through web form
2. System validates and stores student data in SQLite database
3. Admin captures student's face through webcam interface
4. Face encoding is generated and stored as BLOB in database

### Attendance Marking Flow
1. Student stands in front of camera for face recognition
2. System captures image and extracts face encoding
3. Encoding is compared against stored student face data
4. If match found with sufficient confidence, attendance is marked
5. Optional SMS notification sent to student
6. Attendance record stored with timestamp

### Data Export Flow
1. Admin selects date range for export
2. System queries attendance records within specified dates
3. Data is formatted and exported as CSV file
4. File is made available for download

## External Dependencies

### Python Libraries
- **Flask**: Web framework and routing
- **OpenCV**: Image processing and camera access
- **face_recognition**: Facial recognition algorithms
- **Pillow**: Image manipulation
- **werkzeug**: Security utilities for password hashing

### Frontend Dependencies
- **Bootstrap 5**: UI framework (CDN)
- **Font Awesome 6**: Icons (CDN)
- **WebRTC**: Browser camera access

### Optional Services
- **SMS API**: Configurable SMS service for notifications (requires API key)

## Deployment Strategy

### Local Development
- SQLite database for simplicity and portability
- File-based storage for face images
- Environment variables for configuration
- VS Code integration with debug configuration
- Cross-platform startup scripts (Windows/macOS/Linux)
- Virtual environment setup with dependency management
- Complete local development guide with troubleshooting

### Database Structure
- **students table**: Stores student information and face encodings
- **attendance table**: Records attendance events with foreign key relationships
- **Indexes**: Optimized for common queries on student_id and date fields

### Security Considerations
- Password hashing for admin authentication
- Session-based authentication
- Input validation for all user inputs
- Face recognition confidence thresholds to prevent false positives

### Configuration
- Environment variables for sensitive data (SMS API keys, session secrets)
- Configurable attendance confidence thresholds
- Optional SMS notification system

The system is designed to be self-contained and portable, making it suitable for educational institutions wanting a simple but effective attendance tracking solution.