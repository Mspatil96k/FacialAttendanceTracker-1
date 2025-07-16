import os
import logging
from datetime import datetime

def send_sms_notification(student_id, student_name, phone_number=None):
    """
    Send SMS notification for attendance marking
    
    Args:
        student_id (str): Student identifier
        student_name (str): Student name
        phone_number (str, optional): Phone number to send SMS to
    
    Returns:
        bool: True if SMS sent successfully, False otherwise
    """
    try:
        # Get SMS service configuration from environment
        sms_api_key = os.getenv('SMS_API_KEY')
        sms_enabled = os.getenv('SMS_ENABLED', 'false').lower() == 'true'
        
        if not sms_enabled:
            logging.info("SMS notifications are disabled")
            return True
        
        if not sms_api_key:
            logging.warning("SMS API key not configured")
            return False
        
        # Get phone number if not provided
        if not phone_number:
            phone_number = get_student_phone(student_id)
        
        if not phone_number:
            logging.warning(f"No phone number available for student {student_id}")
            return False
        
        # Prepare SMS message
        current_time = datetime.now().strftime('%H:%M')
        current_date = datetime.now().strftime('%Y-%m-%d')
        
        message = f"Attendance marked for {student_name} (ID: {student_id}) at {current_time} on {current_date}."
        
        # Send SMS using configured service
        success = send_sms_via_api(phone_number, message, sms_api_key)
        
        if success:
            logging.info(f"SMS notification sent to {phone_number} for student {student_id}")
        else:
            logging.error(f"Failed to send SMS notification for student {student_id}")
        
        return success
        
    except Exception as e:
        logging.error(f"Error sending SMS notification: {e}")
        return False

def send_sms_via_api(phone_number, message, api_key):
    """
    Send SMS using external API service
    
    Args:
        phone_number (str): Recipient phone number
        message (str): SMS message
        api_key (str): API key for SMS service
    
    Returns:
        bool: True if sent successfully, False otherwise
    """
    try:
        import requests
        
        # Example implementation for a generic SMS API
        # Replace with actual SMS service provider API
        
        sms_provider = os.getenv('SMS_PROVIDER', 'twilio')  # default to Twilio
        
        if sms_provider.lower() == 'twilio':
            return send_twilio_sms(phone_number, message, api_key)
        elif sms_provider.lower() == 'nexmo':
            return send_nexmo_sms(phone_number, message, api_key)
        else:
            # Generic SMS API implementation
            return send_generic_sms(phone_number, message, api_key)
            
    except Exception as e:
        logging.error(f"Error in SMS API call: {e}")
        return False

def send_twilio_sms(phone_number, message, api_key):
    """
    Send SMS using Twilio API
    
    Args:
        phone_number (str): Recipient phone number
        message (str): SMS message
        api_key (str): Twilio API key
    
    Returns:
        bool: True if sent successfully, False otherwise
    """
    try:
        # Placeholder for Twilio implementation
        # In real implementation, you would use Twilio's Python SDK
        
        account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        auth_token = api_key
        from_number = os.getenv('TWILIO_PHONE_NUMBER')
        
        if not all([account_sid, auth_token, from_number]):
            logging.error("Twilio configuration incomplete")
            return False
        
        # Mock implementation - replace with actual Twilio SDK calls
        logging.info(f"Would send Twilio SMS to {phone_number}: {message}")
        return True
        
    except Exception as e:
        logging.error(f"Twilio SMS error: {e}")
        return False

def send_nexmo_sms(phone_number, message, api_key):
    """
    Send SMS using Nexmo (Vonage) API
    
    Args:
        phone_number (str): Recipient phone number
        message (str): SMS message
        api_key (str): Nexmo API key
    
    Returns:
        bool: True if sent successfully, False otherwise
    """
    try:
        # Placeholder for Nexmo implementation
        api_secret = os.getenv('NEXMO_API_SECRET')
        
        if not api_secret:
            logging.error("Nexmo API secret not configured")
            return False
        
        # Mock implementation - replace with actual Nexmo SDK calls
        logging.info(f"Would send Nexmo SMS to {phone_number}: {message}")
        return True
        
    except Exception as e:
        logging.error(f"Nexmo SMS error: {e}")
        return False

def send_generic_sms(phone_number, message, api_key):
    """
    Send SMS using a generic SMS API
    
    Args:
        phone_number (str): Recipient phone number
        message (str): SMS message
        api_key (str): Generic API key
    
    Returns:
        bool: True if sent successfully, False otherwise
    """
    try:
        import requests
        
        # Generic SMS API endpoint
        api_url = os.getenv('SMS_API_URL', 'https://api.smsservice.com/send')
        
        payload = {
            'api_key': api_key,
            'to': phone_number,
            'message': message,
            'from': os.getenv('SMS_FROM_NUMBER', 'AttendanceSystem')
        }
        
        response = requests.post(api_url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('success'):
                return True
        
        logging.error(f"SMS API error: {response.status_code} - {response.text}")
        return False
        
    except Exception as e:
        logging.error(f"Generic SMS API error: {e}")
        return False

def get_student_phone(student_id):
    """
    Get student phone number from database
    
    Args:
        student_id (str): Student identifier
    
    Returns:
        str or None: Phone number if found, None otherwise
    """
    try:
        from models import Student
        student = Student.get_by_student_id(student_id)
        return student['phone'] if student else None
    except Exception as e:
        logging.error(f"Error getting student phone: {e}")
        return None

def send_attendance_notification(student_id, student_name):
    """
    Send attendance notification to student and/or parents
    
    Args:
        student_id (str): Student identifier
        student_name (str): Student name
    
    Returns:
        bool: True if notification sent successfully, False otherwise
    """
    try:
        # Check if SMS notifications are enabled
        if not os.getenv('SMS_ENABLED', 'false').lower() == 'true':
            return True
        
        # Get student phone number
        phone_number = get_student_phone(student_id)
        
        if phone_number:
            return send_sms_notification(student_id, student_name, phone_number)
        else:
            logging.info(f"No phone number available for attendance notification: {student_id}")
            return True
            
    except Exception as e:
        logging.error(f"Error sending attendance notification: {e}")
        return False

def send_bulk_notifications(student_list, message_template):
    """
    Send bulk SMS notifications to multiple students
    
    Args:
        student_list (list): List of student dictionaries with id, name, phone
        message_template (str): Message template with placeholders
    
    Returns:
        dict: Results summary with success/failure counts
    """
    try:
        results = {'success': 0, 'failed': 0, 'skipped': 0}
        
        for student in student_list:
            student_id = student.get('student_id')
            student_name = student.get('name')
            phone_number = student.get('phone')
            
            if not phone_number:
                results['skipped'] += 1
                continue
            
            # Format message
            message = message_template.format(
                name=student_name,
                student_id=student_id,
                date=datetime.now().strftime('%Y-%m-%d'),
                time=datetime.now().strftime('%H:%M')
            )
            
            success = send_sms_notification(student_id, student_name, phone_number)
            
            if success:
                results['success'] += 1
            else:
                results['failed'] += 1
        
        logging.info(f"Bulk SMS results: {results}")
        return results
        
    except Exception as e:
        logging.error(f"Error sending bulk notifications: {e}")
        return {'success': 0, 'failed': 0, 'skipped': 0}
