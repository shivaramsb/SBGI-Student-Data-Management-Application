"""
Configuration file for Student Data Management Application
Sanjay Bhokare Group of Institutes, Miraj
"""

import os
import sys
from datetime import timedelta

# Application Configuration
class Config:
    """Application configuration class"""
    
    # College Information (Official Letterhead Format)
    COLLEGE_PARENT_ORG = "Shri Ambabai Talim Sanstha's"
    COLLEGE_NAME = "SANJAY BHOKARE GROUP OF INSTITUTES, MIRAJ"
    COLLEGE_DEPARTMENTS = "Faculty of Engineering, Management & Polytechnic"
    COLLEGE_APPROVALS = "Approved by A.I.C.T.E. New Delhi, Recognised by Government of Maharashtra and DTE, Mumbai"
    COLLEGE_AFFILIATION = "Affiliated to Dr. Babasaheb Ambedkar Technological University, Lonere and M.S.B.T.E. Mumbai"
    COLLEGE_SUBTITLE = "An Autonomous Institute - Faculty of Engineering"
    
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sbgi-student-data-2026-secure-key'
    
    # Database Configuration
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # Fix for PyInstaller: Use directory where executable is located
    if getattr(sys, 'frozen', False):
        # Running as compiled executable
        BASE_DIR = os.path.dirname(sys.executable)
    
    DATABASE_PATH = os.path.join(BASE_DIR, 'students_data.db')
    
    # Session Configuration
    SESSION_COOKIE_NAME = 'sbgi_session'
    PERMANENT_SESSION_LIFETIME = timedelta(hours=8)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    # Branch Options
    BRANCHES = [
        'Civil Engineering',
        'Computer Engineering',
        'Electrical Engineering',
        'E&TC Engineering',
        'Mechanical Engineering',
        'AIML Engineering',
        'Electronics and Computer Science Engineering'
    ]
    
    # Class Options
    CLASSES = [
        'First Year',
        'Second Year',
        'Third Year',
        'Final Year'
    ]
    
    # Validation Rules
    MIN_STUDENT_AGE = 15
    MAX_STUDENT_AGE = 50
    PHONE_LENGTH = 10
    ABC_ID_LENGTH = 12  # Exactly 12 digits
    PRN_MIN_LENGTH = 10  # Minimum PRN characters
    PRN_MAX_LENGTH = 14  # Maximum PRN characters
    
    # UI Theme Colors (customizable)
    PRIMARY_COLOR = '#1a237e'  # Deep Blue
    SECONDARY_COLOR = '#0d47a1'  # Blue
    ACCENT_COLOR = '#2196f3'  # Light Blue
    SUCCESS_COLOR = '#4caf50'  # Green
    ERROR_COLOR = '#f44336'  # Red
    WARNING_COLOR = '#ff9800'  # Orange
