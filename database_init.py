import os
import sqlite3
from models import create_tables

def init_database():
    """Initialize the database and create necessary directories"""
    # Create database directory if it doesn't exist
    os.makedirs('database', exist_ok=True)
    
    # Create face_data directory if it doesn't exist
    os.makedirs('face_data', exist_ok=True)
    
    # Create static directory if it doesn't exist
    os.makedirs('static', exist_ok=True)
    
    # Create database tables
    create_tables()
    
    print("Database initialized successfully!")

if __name__ == '__main__':
    init_database()
