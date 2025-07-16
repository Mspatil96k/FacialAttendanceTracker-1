import os
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_file
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.middleware.proxy_fix import ProxyFix
import sqlite3
from datetime import datetime
import base64
import io

# Load environment variables for local development
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # dotenv not available, use default environment variables
    pass

# Import our modules
from database_init import init_database
from register_student import register_new_student
from capture_face import capture_and_save_face, load_known_faces
from mark_attendance import mark_student_attendance, get_attendance_records
from export_csv import export_attendance_to_csv
from sms_service import send_sms_notification

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "facial_attendance_secret_key_2024")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Initialize database
init_database()

# Admin credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD_HASH = generate_password_hash("admin123")

def login_required(f):
    """Decorator to require login for admin routes"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Main landing page"""
    if 'logged_in' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == ADMIN_USERNAME and check_password_hash(ADMIN_PASSWORD_HASH, password):
            session['logged_in'] = True
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Admin logout"""
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Admin dashboard"""
    try:
        conn = sqlite3.connect('database/students.db')
        cursor = conn.cursor()
        
        # Get total students
        cursor.execute('SELECT COUNT(*) FROM students')
        total_students = cursor.fetchone()[0]
        
        # Get today's attendance
        today = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('SELECT COUNT(*) FROM attendance WHERE date = ?', (today,))
        today_attendance = cursor.fetchone()[0]
        
        # Get recent attendance records
        cursor.execute('''
            SELECT s.name, s.student_id, a.date, a.time 
            FROM attendance a 
            JOIN students s ON a.student_id = s.id 
            ORDER BY a.date DESC, a.time DESC 
            LIMIT 10
        ''')
        recent_attendance = cursor.fetchall()
        
        conn.close()
        
        return render_template('dashboard.html', 
                             total_students=total_students,
                             today_attendance=today_attendance,
                             recent_attendance=recent_attendance)
    except Exception as e:
        logging.error(f"Dashboard error: {e}")
        flash('Error loading dashboard data.', 'error')
        return render_template('dashboard.html', 
                             total_students=0, 
                             today_attendance=0, 
                             recent_attendance=[])

@app.route('/register')
@login_required
def register():
    """Student registration page"""
    return render_template('register.html')

@app.route('/register_student', methods=['POST'])
@login_required
def register_student():
    """Handle student registration"""
    try:
        name = request.form.get('name')
        student_id = request.form.get('student_id')
        email = request.form.get('email')
        phone = request.form.get('phone')
        
        if not all([name, student_id, email]):
            flash('Please fill in all required fields.', 'error')
            return redirect(url_for('register'))
        
        # Validate and format phone number if provided
        if phone:
            from sms_service import format_phone_number
            formatted_phone = format_phone_number(phone)
            if not formatted_phone:
                flash('Invalid phone number format. Please include country code (e.g., +1234567890).', 'error')
                return redirect(url_for('register'))
            phone = formatted_phone
        
        success = register_new_student(name, student_id, email, phone)
        if success:
            flash('Student registered successfully! Now capture their face.', 'success')
            return redirect(url_for('capture', student_id=student_id))
        else:
            flash('Error registering student. Student ID may already exist.', 'error')
            return redirect(url_for('register'))
            
    except Exception as e:
        logging.error(f"Registration error: {e}")
        flash('Error during registration.', 'error')
        return redirect(url_for('register'))

@app.route('/capture/<student_id>')
@login_required
def capture(student_id):
    """Face capture page for a specific student"""
    try:
        conn = sqlite3.connect('database/students.db')
        cursor = conn.cursor()
        cursor.execute('SELECT name FROM students WHERE student_id = ?', (student_id,))
        student = cursor.fetchone()
        conn.close()
        
        if not student:
            flash('Student not found.', 'error')
            return redirect(url_for('dashboard'))
            
        return render_template('capture.html', student_id=student_id, student_name=student[0])
    except Exception as e:
        logging.error(f"Capture page error: {e}")
        flash('Error loading capture page.', 'error')
        return redirect(url_for('dashboard'))

@app.route('/save_face', methods=['POST'])
@login_required
def save_face():
    """Save captured face image"""
    try:
        data = request.get_json()
        student_id = data.get('student_id')
        image_data = data.get('image_data')
        
        if not student_id or not image_data:
            return jsonify({'success': False, 'message': 'Missing data'})
        
        # Pass image data directly to capture function
        success = capture_and_save_face(image_data, student_id)
        
        if success:
            return jsonify({'success': True, 'message': 'Face captured successfully!'})
        else:
            return jsonify({'success': False, 'message': 'No face detected in image'})
            
    except Exception as e:
        logging.error(f"Save face error: {e}")
        return jsonify({'success': False, 'message': 'Error saving face data'})

@app.route('/attendance')
@login_required
def attendance():
    """Attendance marking page"""
    return render_template('attendance.html')

@app.route('/mark_attendance', methods=['POST'])
def mark_attendance():
    """Mark attendance using face recognition"""
    try:
        data = request.get_json()
        image_data = data.get('image_data')
        
        if not image_data:
            return jsonify({'success': False, 'message': 'No image data received'})
        
        # Perform face recognition and mark attendance
        result = mark_student_attendance(image_data)
        
        return jsonify(result)
        
    except Exception as e:
        logging.error(f"Mark attendance error: {e}")
        return jsonify({'success': False, 'message': 'Error processing attendance'})

@app.route('/attendance_records')
@login_required
def attendance_records():
    """View attendance records"""
    try:
        records = get_attendance_records()
        return render_template('attendance_records.html', records=records)
    except Exception as e:
        logging.error(f"Attendance records error: {e}")
        flash('Error loading attendance records.', 'error')
        return redirect(url_for('dashboard'))

@app.route('/export_csv')
@login_required
def export_csv():
    """Export attendance records to CSV"""
    try:
        csv_file = export_attendance_to_csv()
        if csv_file:
            return send_file(csv_file, as_attachment=True, download_name='attendance_report.csv')
        else:
            flash('Error generating CSV file.', 'error')
            return redirect(url_for('dashboard'))
    except Exception as e:
        logging.error(f"CSV export error: {e}")
        flash('Error exporting data.', 'error')
        return redirect(url_for('dashboard'))

@app.route('/students')
@login_required
def students():
    """View all registered students"""
    try:
        conn = sqlite3.connect('database/students.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, student_id, email, phone, created_at FROM students ORDER BY created_at DESC')
        students = cursor.fetchall()
        conn.close()
        
        return render_template('students.html', students=students)
    except Exception as e:
        logging.error(f"Students page error: {e}")
        flash('Error loading students data.', 'error')
        return redirect(url_for('dashboard'))

@app.route('/test_sms', methods=['POST'])
@login_required
def test_sms():
    """Test SMS functionality"""
    try:
        data = request.get_json()
        phone_number = data.get('phone_number')
        
        if not phone_number:
            return jsonify({'success': False, 'message': 'Phone number is required'})
        
        from sms_service import send_sms_notification
        success = send_sms_notification('TEST001', 'Test Student', phone_number)
        
        if success:
            return jsonify({'success': True, 'message': 'Test SMS sent successfully!'})
        else:
            return jsonify({'success': False, 'message': 'Failed to send SMS. Check Twilio configuration.'})
            
    except Exception as e:
        logging.error(f"Test SMS error: {e}")
        return jsonify({'success': False, 'message': 'Error sending test SMS'})

@app.route('/delete_all_students', methods=['POST'])
@login_required
def delete_all_students():
    """Delete all registered students and their data"""
    try:
        from models import Student
        import shutil
        
        # Delete all students from database
        success = Student.delete_all()
        
        if success:
            # Also clean up face image files if they exist
            face_images_dir = 'face_images'
            if os.path.exists(face_images_dir):
                shutil.rmtree(face_images_dir)
                os.makedirs(face_images_dir, exist_ok=True)
            
            flash('All students and attendance records have been deleted successfully.', 'success')
            return jsonify({'success': True, 'message': 'All students deleted successfully!'})
        else:
            return jsonify({'success': False, 'message': 'Error deleting students from database.'})
            
    except Exception as e:
        logging.error(f"Delete all students error: {e}")
        return jsonify({'success': False, 'message': 'Error deleting students.'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
