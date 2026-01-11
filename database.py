"""
Database operations for Student Data Management Application
Handles SQLite database connections and CRUD operations
"""

import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

class Database:
    def __init__(self):
        self.db_path = Config.DATABASE_PATH
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    def init_database(self):
        """Initialize database with required tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create Students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                prn_number TEXT UNIQUE NOT NULL,
                abc_id TEXT NOT NULL,
                student_name TEXT NOT NULL,
                mother_name TEXT NOT NULL,
                branch TEXT NOT NULL,
                class TEXT NOT NULL,
                student_phone TEXT NOT NULL,
                parent_phone TEXT NOT NULL,
                email TEXT NOT NULL,
                birthdate TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_by TEXT
            )
        ''')
        
        # Create default admin user if not exists
        cursor.execute('SELECT COUNT(*) as count FROM users WHERE username = ?', ('admin',))
        if cursor.fetchone()['count'] == 0:
            password_hash = generate_password_hash('admin123')
            cursor.execute(
                'INSERT INTO users (username, password_hash, full_name) VALUES (?, ?, ?)',
                ('admin', password_hash, 'Administrator')
            )
        
        conn.commit()
        conn.close()
    
    # User Management
    def authenticate_user(self, username, password):
        """Authenticate user credentials"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            return {
                'id': user['id'],
                'username': user['username'],
                'full_name': user['full_name']
            }
        return None
    
    def get_user_by_id(self, user_id):
        """Get user by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, full_name FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return dict(user)
        return None
    
    # Student Management
    def check_prn_exists(self, prn_number):
        """Check if PRN number already exists"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM students WHERE prn_number = ?', (prn_number,))
        result = cursor.fetchone()
        conn.close()
        return result is not None
    
    def add_student(self, student_data):
        """Add a new student record"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Check for duplicate PRN
            if self.check_prn_exists(student_data['prn_number']):
                return {
                    'success': False,
                    'error': f'PRN Number {student_data["prn_number"]} already exists. Please use a unique PRN.'
                }
            
            cursor.execute('''
                INSERT INTO students (
                    prn_number, abc_id, student_name, mother_name, 
                    branch, class, student_phone, parent_phone, 
                    email, birthdate
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                student_data['prn_number'],
                student_data['abc_id'],
                student_data['student_name'],
                student_data['mother_name'],
                student_data['branch'],
                student_data['class'],
                student_data['student_phone'],
                student_data['parent_phone'],
                student_data['email'],
                student_data['birthdate']
            ))
            
            conn.commit()
            student_id = cursor.lastrowid
            conn.close()
            
            return {
                'success': True,
                'student_id': student_id
            }
            
        except Exception as e:
            conn.close()
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_all_students(self):
        """Get all student records"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM students 
            ORDER BY created_at DESC
        ''')
        students = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return students
    
    def get_student_by_prn(self, prn_number):
        """Get student by PRN number"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM students WHERE prn_number = ?', (prn_number,))
        student = cursor.fetchone()
        conn.close()
        
        if student:
            return dict(student)
        return None
    
    def get_student_count(self):
        """Get total number of students"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) as count FROM students')
        count = cursor.fetchone()['count']
        conn.close()
        return count
    
    def search_students(self, search_term):
        """Search students by name, PRN, or email"""
        conn = self.get_connection()
        cursor = conn.cursor()
        search_pattern = f'%{search_term}%'
        cursor.execute('''
            SELECT * FROM students 
            WHERE prn_number LIKE ? OR student_name LIKE ? OR email LIKE ?
            ORDER BY created_at DESC
        ''', (search_pattern, search_pattern, search_pattern))
        students = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return students
    
    def get_students_by_branch(self, branch):
        """Get all students in a specific branch"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM students 
            WHERE branch = ?
            ORDER BY created_at DESC
        ''', (branch,))
        students = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return students
    
    def delete_student(self, student_id):
        """Delete a student record by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Check if student exists
            cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
            student = cursor.fetchone()
            
            if not student:
                conn.close()
                return {'success': False, 'error': 'Student not found'}
            
            # Delete the student
            cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
            conn.commit()
            conn.close()
            return {'success': True}
        except Exception as e:
            conn.close()
            return {'success': False, 'error': str(e)}
