import sqlite3
import os
from datetime import datetime

def get_db_connection():
    """Get database connection"""
    db_path = 'database/students.db'
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """Create database tables if they don't exist"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            student_id TEXT UNIQUE NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            face_encoding BLOB,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )
    ''')
    
    # Create indexes for better performance
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_student_id ON students(student_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_attendance_date ON attendance(date)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_attendance_student ON attendance(student_id)')
    
    conn.commit()
    conn.close()

class Student:
    """Student model"""
    
    @staticmethod
    def create(name, student_id, email, phone=None):
        """Create a new student"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO students (name, student_id, email, phone)
                VALUES (?, ?, ?, ?)
            ''', (name, student_id, email, phone))
            conn.commit()
            student_db_id = cursor.lastrowid
            conn.close()
            return student_db_id
        except sqlite3.IntegrityError:
            return None
    
    @staticmethod
    def get_by_student_id(student_id):
        """Get student by student_id"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE student_id = ?', (student_id,))
        student = cursor.fetchone()
        conn.close()
        return student
    
    @staticmethod
    def get_by_id(id):
        """Get student by database id"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE id = ?', (id,))
        student = cursor.fetchone()
        conn.close()
        return student
    
    @staticmethod
    def update_face_encoding(student_id, face_encoding):
        """Update student's face encoding"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE students SET face_encoding = ? WHERE student_id = ?
            ''', (face_encoding, student_id))
            conn.commit()
            conn.close()
            return True
        except Exception:
            return False
    
    @staticmethod
    def get_all():
        """Get all students"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students ORDER BY created_at DESC')
        students = cursor.fetchall()
        conn.close()
        return students
    
    @staticmethod
    def get_all_with_faces():
        """Get all students who have face encodings"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE face_encoding IS NOT NULL')
        students = cursor.fetchall()
        conn.close()
        return students
    
    @staticmethod
    def delete_all():
        """Delete all students and their attendance records"""
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Delete attendance records first (due to foreign key constraint)
            cursor.execute('DELETE FROM attendance')
            
            # Delete all students
            cursor.execute('DELETE FROM students')
            
            # Reset auto-increment counters
            cursor.execute('DELETE FROM sqlite_sequence WHERE name IN ("students", "attendance")')
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error deleting all students: {e}")
            return False

class Attendance:
    """Attendance model"""
    
    @staticmethod
    def mark(student_id, date=None, time=None):
        """Mark attendance for a student"""
        if date is None:
            date = datetime.now().strftime('%Y-%m-%d')
        if time is None:
            time = datetime.now().strftime('%H:%M:%S')
        
        try:
            # Check if already marked today
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id FROM attendance WHERE student_id = ? AND date = ?
            ''', (student_id, date))
            
            if cursor.fetchone():
                conn.close()
                return False, "Attendance already marked for today"
            
            # Mark attendance
            cursor.execute('''
                INSERT INTO attendance (student_id, date, time)
                VALUES (?, ?, ?)
            ''', (student_id, date, time))
            conn.commit()
            conn.close()
            return True, "Attendance marked successfully"
        except Exception as e:
            return False, f"Error marking attendance: {str(e)}"
    
    @staticmethod
    def get_by_date(date):
        """Get attendance records for a specific date"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, s.name, s.student_id
            FROM attendance a
            JOIN students s ON a.student_id = s.id
            WHERE a.date = ?
            ORDER BY a.time
        ''', (date,))
        records = cursor.fetchall()
        conn.close()
        return records
    
    @staticmethod
    def get_all():
        """Get all attendance records"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, s.name, s.student_id
            FROM attendance a
            JOIN students s ON a.student_id = s.id
            ORDER BY a.date DESC, a.time DESC
        ''')
        records = cursor.fetchall()
        conn.close()
        return records
    
    @staticmethod
    def get_student_attendance(student_id):
        """Get attendance records for a specific student"""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM attendance WHERE student_id = ? ORDER BY date DESC, time DESC
        ''', (student_id,))
        records = cursor.fetchall()
        conn.close()
        return records
