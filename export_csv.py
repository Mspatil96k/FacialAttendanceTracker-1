import csv
import os
import logging
from datetime import datetime, timedelta
from models import Attendance, Student

def export_attendance_to_csv(start_date=None, end_date=None, filename=None):
    """
    Export attendance records to CSV file
    
    Args:
        start_date (str, optional): Start date filter (YYYY-MM-DD)
        end_date (str, optional): End date filter (YYYY-MM-DD)
        filename (str, optional): Custom filename
    
    Returns:
        str: Path to generated CSV file or None if failed
    """
    try:
        # Default to last 30 days if no date range specified
        if not start_date or not end_date:
            end_date = datetime.now().strftime('%Y-%m-%d')
            start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        
        # Generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'static/attendance_report_{timestamp}.csv'
        
        # Ensure static directory exists
        os.makedirs('static', exist_ok=True)
        
        # Get attendance records
        all_records = Attendance.get_all()
        
        # Filter by date range
        filtered_records = []
        for record in all_records:
            record_date = record['date']
            if start_date <= record_date <= end_date:
                filtered_records.append(record)
        
        # Write CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Date', 'Time', 'Student ID', 'Student Name', 'Email']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data
            for record in filtered_records:
                writer.writerow({
                    'Date': record['date'],
                    'Time': record['time'],
                    'Student ID': record['student_id'],
                    'Student Name': record['name'],
                    'Email': get_student_email(record['student_id'])
                })
        
        logging.info(f"CSV export completed: {filename} ({len(filtered_records)} records)")
        return filename
        
    except Exception as e:
        logging.error(f"Error exporting to CSV: {e}")
        return None

def get_student_email(student_id):
    """
    Get student email by student ID
    
    Args:
        student_id (str): Student identifier
    
    Returns:
        str: Student email or empty string if not found
    """
    try:
        student = Student.get_by_student_id(student_id)
        return student['email'] if student else ''
    except Exception:
        return ''

def export_student_list_to_csv(filename=None):
    """
    Export complete student list to CSV
    
    Args:
        filename (str, optional): Custom filename
    
    Returns:
        str: Path to generated CSV file or None if failed
    """
    try:
        # Generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'static/students_list_{timestamp}.csv'
        
        # Ensure static directory exists
        os.makedirs('static', exist_ok=True)
        
        # Get all students
        students = Student.get_all()
        
        # Write CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Student ID', 'Name', 'Email', 'Phone', 'Has Face Data', 'Registration Date']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data
            for student in students:
                writer.writerow({
                    'Student ID': student['student_id'],
                    'Name': student['name'],
                    'Email': student['email'],
                    'Phone': student['phone'] or '',
                    'Has Face Data': 'Yes' if student['face_encoding'] else 'No',
                    'Registration Date': student['created_at']
                })
        
        logging.info(f"Student list CSV export completed: {filename} ({len(students)} records)")
        return filename
        
    except Exception as e:
        logging.error(f"Error exporting student list to CSV: {e}")
        return None

def export_attendance_summary_to_csv(filename=None):
    """
    Export attendance summary with statistics to CSV
    
    Args:
        filename (str, optional): Custom filename
    
    Returns:
        str: Path to generated CSV file or None if failed
    """
    try:
        # Generate filename if not provided
        if not filename:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'static/attendance_summary_{timestamp}.csv'
        
        # Ensure static directory exists
        os.makedirs('static', exist_ok=True)
        
        # Get all students and their attendance
        students = Student.get_all()
        
        # Calculate attendance statistics for each student
        summary_data = []
        for student in students:
            attendance_records = Attendance.get_student_attendance(student['id'])
            total_days = len(attendance_records)
            
            # Get unique dates attended
            dates_attended = set(record['date'] for record in attendance_records)
            unique_days = len(dates_attended)
            
            summary_data.append({
                'Student ID': student['student_id'],
                'Name': student['name'],
                'Email': student['email'],
                'Total Attendance Records': total_days,
                'Unique Days Attended': unique_days,
                'Has Face Data': 'Yes' if student['face_encoding'] else 'No',
                'Last Attendance': max([record['date'] for record in attendance_records]) if attendance_records else 'Never'
            })
        
        # Write CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            if summary_data:
                fieldnames = summary_data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write header
                writer.writeheader()
                
                # Write data
                writer.writerows(summary_data)
        
        logging.info(f"Attendance summary CSV export completed: {filename} ({len(summary_data)} records)")
        return filename
        
    except Exception as e:
        logging.error(f"Error exporting attendance summary to CSV: {e}")
        return None

def export_daily_report_to_csv(date=None, filename=None):
    """
    Export daily attendance report to CSV
    
    Args:
        date (str, optional): Date for report (YYYY-MM-DD), defaults to today
        filename (str, optional): Custom filename
    
    Returns:
        str: Path to generated CSV file or None if failed
    """
    try:
        if not date:
            date = datetime.now().strftime('%Y-%m-%d')
        
        # Generate filename if not provided
        if not filename:
            filename = f'static/daily_report_{date.replace("-", "")}.csv'
        
        # Ensure static directory exists
        os.makedirs('static', exist_ok=True)
        
        # Get all students
        all_students = Student.get_all()
        
        # Get attendance for the date
        attendance_records = Attendance.get_by_date(date)
        present_student_ids = {record['student_id'] for record in attendance_records}
        
        # Create attendance mapping
        attendance_map = {}
        for record in attendance_records:
            attendance_map[record['student_id']] = record['time']
        
        # Write CSV file
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Student ID', 'Name', 'Status', 'Time', 'Email']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data for all students
            for student in all_students:
                student_id = student['student_id']
                status = 'Present' if student_id in present_student_ids else 'Absent'
                time = attendance_map.get(student_id, '') if status == 'Present' else ''
                
                writer.writerow({
                    'Student ID': student_id,
                    'Name': student['name'],
                    'Status': status,
                    'Time': time,
                    'Email': student['email']
                })
        
        logging.info(f"Daily report CSV export completed: {filename} (Date: {date})")
        return filename
        
    except Exception as e:
        logging.error(f"Error exporting daily report to CSV: {e}")
        return None
