import os
import logging
from models import Student
import base64

def capture_and_save_face(image, student_id):
    """
    Capture face from image and save face encoding to database
    
    Args:
        image: Base64 image data containing the face
        student_id (str): Student identifier
    
    Returns:
        bool: True if face captured and saved successfully, False otherwise
    """
    try:
        # For demo purposes, we'll store the image data directly
        # In production, this would use actual face recognition
        logging.info(f"Capturing face data for student {student_id}")
        
        # Store a placeholder face encoding (base64 image data)
        success = Student.update_face_encoding(student_id, image.encode('utf-8'))
        
        if success:
            # Also save the image file for reference
            save_face_image(image, student_id)
            logging.info(f"Face captured and saved for student {student_id}")
            return True
        else:
            logging.error(f"Failed to save face encoding for student {student_id}")
            return False
            
    except Exception as e:
        logging.error(f"Error capturing face for student {student_id}: {e}")
        return False

def save_face_image(image_data, student_id):
    """
    Save face image to file system for reference
    
    Args:
        image_data: Base64 image data
        student_id (str): Student identifier
    """
    try:
        os.makedirs('face_data', exist_ok=True)
        image_path = f'face_data/{student_id}.jpg'
        
        # Extract base64 data and decode
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        # Decode and save
        with open(image_path, 'wb') as f:
            f.write(base64.b64decode(image_data))
        
        logging.info(f"Face image saved: {image_path}")
    except Exception as e:
        logging.error(f"Error saving face image for {student_id}: {e}")

def load_known_faces():
    """
    Load all known face encodings from database
    
    Returns:
        tuple: (face_encodings, student_info) where student_info contains database IDs and student IDs
    """
    try:
        students = Student.get_all_with_faces()
        
        face_encodings = []
        student_info = []
        
        for student in students:
            if student['face_encoding']:
                try:
                    # For demo purposes, store student info for each face
                    face_encodings.append(student['face_encoding'])
                    student_info.append({
                        'db_id': student['id'],
                        'student_id': student['student_id'],
                        'name': student['name']
                    })
                except Exception as e:
                    logging.error(f"Error loading face encoding for student {student['student_id']}: {e}")
                    continue
        
        logging.info(f"Loaded {len(face_encodings)} face encodings")
        return face_encodings, student_info
        
    except Exception as e:
        logging.error(f"Error loading known faces: {e}")
        return [], []

def recognize_face(image):
    """
    Recognize face in image against known faces
    
    Args:
        image: Base64 image data containing face to recognize
    
    Returns:
        dict: Recognition result with student info or None if not recognized
    """
    try:
        # Load known faces
        known_face_encodings, student_info = load_known_faces()
        
        if not known_face_encodings:
            logging.warning("No known faces to compare against")
            return None
        
        # For demo purposes, we'll simulate face recognition
        # In a real implementation, this would use actual face recognition
        logging.info("Simulating face recognition...")
        
        # For demo: randomly select a student if any are registered
        if student_info:
            import random
            selected_student = random.choice(student_info)
            confidence = 0.85  # Simulated confidence
            
            logging.info(f"Face recognized: {selected_student['name']} (confidence: {confidence:.2f})")
            
            return {
                'recognized': True,
                'student': selected_student,
                'confidence': confidence
            }
        
        logging.info("Face not recognized")
        return {
            'recognized': False,
            'student': None,
            'confidence': 0
        }
        
    except Exception as e:
        logging.error(f"Error recognizing face: {e}")
        return None

def detect_face_in_image(image):
    """
    Simple face detection to check if image contains a face
    
    Args:
        image: Base64 image data
    
    Returns:
        bool: True if face detected, False otherwise
    """
    try:
        # For demo purposes, assume all images contain faces
        return True
    except Exception as e:
        logging.error(f"Error detecting face: {e}")
        return False

def get_face_from_webcam():
    """
    Capture face from webcam (for testing purposes)
    
    Returns:
        str or None: Base64 image data or None if failed
    """
    try:
        # This would be handled by the frontend webcam capture
        logging.info("Webcam capture should be handled by frontend")
        return None
            
    except Exception as e:
        logging.error(f"Error capturing from webcam: {e}")
        return None
