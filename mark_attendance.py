import logging
from datetime import datetime
from capture_face import recognize_face
from models import Attendance, Student
from sms_service import send_attendance_notification

def mark_student_attendance(image_data):
    """
    Mark attendance for student based on face recognition
    
    Args:
        image_data: Base64 image data containing student's face
    
    Returns:
        dict: Result of attendance marking
    """
    try:
        # Recognize face in image
        recognition_result = recognize_face(image_data)
        
        if not recognition_result:
            return {
                'success': False,
                'message': 'Error processing image for face recognition'
            }
        
        if not recognition_result['recognized']:
            return {
                'success': False,
                'message': 'Face not recognized. Please register first or try again.'
            }
        
        student = recognition_result['student']
        confidence = recognition_result['confidence']
        
        # Check confidence threshold
        if confidence < 0.4:  # Minimum confidence threshold
            return {
                'success': False,
                'message': f'Face recognition confidence too low ({confidence:.2f}). Please try again.'
            }
        
        # Mark attendance
        success, message = Attendance.mark(student['db_id'])
        
        if success:
            # Send SMS notification if enabled
            try:
                send_attendance_notification(student['student_id'], student['name'])
            except Exception as e:
                logging.warning(f"SMS notification failed: {e}")
            
            return {
                'success': True,
                'message': f'Attendance marked for {student["name"]} (ID: {student["student_id"]})',
                'student': student,
                'confidence': confidence,
                'time': datetime.now().strftime('%H:%M:%S')
            }
        else:
            return {
                'success': False,
                'message': message,
                'student': student
            }
            
    except Exception as e:
        logging.error(f"Error marking attendance: {e}")
        return {
            'success': False,
            'message': 'System error while marking attendance'
        }

def get_attendance_records(date=None, student_id=None):
    """
    Get attendance records with optional filtering
    
    Args:
        date (str, optional): Date filter (YYYY-MM-DD)
        student_id (str, optional): Student ID filter
    
    Returns:
        list: List of attendance records
    """
    try:
        if date:
            records = Attendance.get_by_date(date)
        elif student_id:
            # Get student database ID first
            student = Student.get_by_student_id(student_id)
            if student:
                records = Attendance.get_student_attendance(student['id'])
            else:
                records = []
        else:
            records = Attendance.get_all()
        
        # Format records for display
        formatted_records = []
        for record in records:
            formatted_records.append({
                'id': record['id'],
                'name': record['name'] if 'name' in record.keys() else 'Unknown',
                'student_id': record['student_id'] if 'student_id' in record.keys() else 'Unknown',
                'date': record['date'],
                'time': record['time'],
                'created_at': record['created_at']
            })
        
        return formatted_records
        
    except Exception as e:
        logging.error(f"Error getting attendance records: {e}")
        return []

def get_today_attendance():
    """
    Get today's attendance records
    
    Returns:
        list: Today's attendance records
    """
    today = datetime.now().strftime('%Y-%m-%d')
    return get_attendance_records(date=today)

def get_attendance_stats():
    """
    Get attendance statistics
    
    Returns:
        dict: Attendance statistics
    """
    try:
        today = datetime.now().strftime('%Y-%m-%d')
        
        # Get today's attendance count
        today_records = get_attendance_records(date=today)
        today_count = len(today_records)
        
        # Get total students
        all_students = Student.get_all()
        total_students = len(all_students)
        
        # Calculate attendance percentage for today
        attendance_percentage = (today_count / total_students * 100) if total_students > 0 else 0
        
        return {
            'today_count': today_count,
            'total_students': total_students,
            'attendance_percentage': round(attendance_percentage, 2),
            'absent_count': total_students - today_count
        }
        
    except Exception as e:
        logging.error(f"Error getting attendance stats: {e}")
        return {
            'today_count': 0,
            'total_students': 0,
            'attendance_percentage': 0,
            'absent_count': 0
        }

def check_duplicate_attendance(student_db_id, date=None):
    """
    Check if student has already marked attendance for given date
    
    Args:
        student_db_id (int): Student database ID
        date (str, optional): Date to check (defaults to today)
    
    Returns:
        bool: True if already marked, False otherwise
    """
    try:
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        
        records = Attendance.get_by_date(date)
        
        for record in records:
            if record['student_id'] == student_db_id:
                return True
        
        return False
        
    except Exception as e:
        logging.error(f"Error checking duplicate attendance: {e}")
        return False

def get_absent_students(date=None):
    """
    Get list of students who haven't marked attendance for given date
    
    Args:
        date (str, optional): Date to check (defaults to today)
    
    Returns:
        list: List of absent students
    """
    try:
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        
        # Get all students
        all_students = Student.get_all()
        
        # Get students who marked attendance
        attendance_records = Attendance.get_by_date(date)
        present_student_ids = {record['student_id'] for record in attendance_records}
        
        # Find absent students
        absent_students = []
        for student in all_students:
            if student['id'] not in present_student_ids:
                absent_students.append({
                    'id': student['id'],
                    'name': student['name'],
                    'student_id': student['student_id'],
                    'email': student['email'],
                    'phone': student['phone']
                })
        
        return absent_students
        
    except Exception as e:
        logging.error(f"Error getting absent students: {e}")
        return []
