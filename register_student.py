import sqlite3
import logging
from models import Student

def register_new_student(name, student_id, email, phone=None):
    """
    Register a new student in the database
    
    Args:
        name (str): Student's full name
        student_id (str): Unique student identifier
        email (str): Student's email address
        phone (str, optional): Student's phone number
    
    Returns:
        bool: True if registration successful, False otherwise
    """
    try:
        # Validate input
        if not all([name, student_id, email]):
            logging.error("Missing required fields for student registration")
            return False
        
        # Create student record
        db_id = Student.create(name, student_id, email, phone)
        
        if db_id:
            logging.info(f"Student registered successfully: {name} (ID: {student_id})")
            return True
        else:
            logging.error(f"Failed to register student: {student_id} (may already exist)")
            return False
            
    except Exception as e:
        logging.error(f"Error registering student: {e}")
        return False

def get_student_info(student_id):
    """
    Get student information by student ID
    
    Args:
        student_id (str): Student identifier
    
    Returns:
        dict or None: Student information if found, None otherwise
    """
    try:
        student = Student.get_by_student_id(student_id)
        if student:
            return {
                'id': student['id'],
                'name': student['name'],
                'student_id': student['student_id'],
                'email': student['email'],
                'phone': student['phone'],
                'created_at': student['created_at']
            }
        return None
    except Exception as e:
        logging.error(f"Error getting student info: {e}")
        return None

def update_student_info(student_id, name=None, email=None, phone=None):
    """
    Update student information
    
    Args:
        student_id (str): Student identifier
        name (str, optional): New name
        email (str, optional): New email
        phone (str, optional): New phone
    
    Returns:
        bool: True if update successful, False otherwise
    """
    try:
        conn = sqlite3.connect('database/students.db')
        cursor = conn.cursor()
        
        # Build update query dynamically
        updates = []
        params = []
        
        if name:
            updates.append("name = ?")
            params.append(name)
        if email:
            updates.append("email = ?")
            params.append(email)
        if phone is not None:  # Allow empty string to clear phone
            updates.append("phone = ?")
            params.append(phone)
        
        if not updates:
            return False
        
        params.append(student_id)
        query = f"UPDATE students SET {', '.join(updates)} WHERE student_id = ?"
        
        cursor.execute(query, params)
        conn.commit()
        
        if cursor.rowcount > 0:
            logging.info(f"Student info updated: {student_id}")
            conn.close()
            return True
        else:
            logging.warning(f"No student found with ID: {student_id}")
            conn.close()
            return False
            
    except Exception as e:
        logging.error(f"Error updating student info: {e}")
        return False

def delete_student(student_id):
    """
    Delete a student and their attendance records
    
    Args:
        student_id (str): Student identifier
    
    Returns:
        bool: True if deletion successful, False otherwise
    """
    try:
        conn = sqlite3.connect('database/students.db')
        cursor = conn.cursor()
        
        # Get student database ID first
        cursor.execute('SELECT id FROM students WHERE student_id = ?', (student_id,))
        student = cursor.fetchone()
        
        if not student:
            logging.warning(f"No student found with ID: {student_id}")
            conn.close()
            return False
        
        db_id = student[0]
        
        # Delete attendance records first (due to foreign key constraint)
        cursor.execute('DELETE FROM attendance WHERE student_id = ?', (db_id,))
        
        # Delete student record
        cursor.execute('DELETE FROM students WHERE id = ?', (db_id,))
        
        conn.commit()
        conn.close()
        
        logging.info(f"Student deleted: {student_id}")
        return True
        
    except Exception as e:
        logging.error(f"Error deleting student: {e}")
        return False

def list_all_students():
    """
    Get list of all registered students
    
    Returns:
        list: List of student dictionaries
    """
    try:
        students = Student.get_all()
        return [
            {
                'id': student['id'],
                'name': student['name'],
                'student_id': student['student_id'],
                'email': student['email'],
                'phone': student['phone'],
                'has_face': student['face_encoding'] is not None,
                'created_at': student['created_at']
            }
            for student in students
        ]
    except Exception as e:
        logging.error(f"Error listing students: {e}")
        return []
