"""
Student Data Management Application
Sanjay Bhokare Group of Institutes, Miraj
Flask-based offline application for student data entry and management
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from datetime import datetime, timedelta
import re
from config import Config
from database import Database

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db = Database()

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, user_data):
        self.id = user_data['id']
        self.username = user_data['username']
        self.full_name = user_data['full_name']

@login_manager.user_loader
def load_user(user_id):
    user_data = db.get_user_by_id(int(user_id))
    if user_data:
        return User(user_data)
    return None

# Validation Functions
def validate_prn(prn):
    """Validate PRN Number format - 10-14 alphanumeric characters"""
    if not prn:
        return False
    if len(prn) < Config.PRN_MIN_LENGTH or len(prn) > Config.PRN_MAX_LENGTH:
        return False
    return bool(re.match(r'^[A-Za-z0-9]+$', prn))

def validate_abc_id(abc_id):
    """Validate ABC ID format - exactly 12 digits"""
    if not abc_id or len(abc_id) != Config.ABC_ID_LENGTH:
        return False
    return bool(re.match(r'^\d{12}$', abc_id))  # Only digits

def validate_name(name):
    """Validate name (alphabets and spaces only)"""
    if not name or len(name) < 3 or len(name) > 100:
        return False
    return bool(re.match(r'^[A-Za-z\s]+$', name))

def validate_phone(phone):
    """Validate phone number (10 digits)"""
    if not phone:
        return False
    return bool(re.match(r'^\d{10}$', phone))

def validate_email(email):
    """Validate email format"""
    if not email:
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_birthdate(birthdate_str):
    """Validate birthdate and age - accepts dd/mm/yyyy format"""
    try:
        # Try to parse dd/mm/yyyy format
        birthdate = datetime.strptime(birthdate_str, '%d/%m/%Y')
        
        # Check year range (1900 to current year)
        current_year = datetime.now().year
        if birthdate.year < 1900 or birthdate.year > current_year:
            return False
        
        today = datetime.now()
        age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
        
        # Age must be between 15 and 50 years
        return 15 <= age <= 50
    except:
        return False

def convert_date_for_storage(date_str):
    """Convert dd/mm/yyyy to yyyy-mm-dd for database storage"""
    try:
        date_obj = datetime.strptime(date_str, '%d/%m/%Y')
        return date_obj.strftime('%Y-%m-%d')
    except:
        return date_str

def validate_student_data(data):
    """Validate all student data"""
    errors = []
    
    # Auto-capitalize names
    if 'student_name' in data:
        data['student_name'] = data['student_name'].upper()
    if 'mother_name' in data:
        data['mother_name'] = data['mother_name'].upper()
    
    if not validate_prn(data.get('prn_number', '')):
        errors.append(f'Invalid PRN Number (must be {Config.PRN_MIN_LENGTH}-{Config.PRN_MAX_LENGTH} alphanumeric characters)')
    
    if not validate_abc_id(data.get('abc_id', '')):
        errors.append(f'Invalid ABC ID (must be exactly {Config.ABC_ID_LENGTH} digits)')
    
    if not validate_name(data.get('student_name', '')):
        errors.append('Invalid Student Name (3-100 characters, alphabets only)')
    
    if not validate_name(data.get('mother_name', '')):
        errors.append('Invalid Mother Name (3-100 characters, alphabets only)')
    
    if data.get('branch', '') not in Config.BRANCHES:
        errors.append('Invalid Branch selection')
    
    if data.get('class', '') not in Config.CLASSES:
        errors.append('Invalid Class selection')
    
    if not validate_phone(data.get('student_phone', '')):
        errors.append('Invalid Student Phone (must be 10 digits)')
    
    if not validate_phone(data.get('parent_phone', '')):
        errors.append('Invalid Parent Phone (must be 10 digits)')
    
    if not validate_email(data.get('email', '')):
        errors.append('Invalid Email format')
    
    if not validate_birthdate(data.get('birthdate', '')):
        errors.append(f'Invalid Birthdate (student must be at least {Config.MIN_STUDENT_AGE} years old, use dd/mm/yyyy format)')
    else:
        # Convert date format for database storage
        data['birthdate'] = convert_date_for_storage(data['birthdate'])
    
    return errors

# Routes
@app.route('/')
def index():
    """Student data entry form"""
    return render_template('index.html', 
                         college_parent_org=Config.COLLEGE_PARENT_ORG,
                         college_name=Config.COLLEGE_NAME,
                         college_departments=Config.COLLEGE_DEPARTMENTS,
                         college_approvals=Config.COLLEGE_APPROVALS,
                         college_affiliation=Config.COLLEGE_AFFILIATION,
                         college_subtitle=Config.COLLEGE_SUBTITLE,
                         branches=Config.BRANCHES,
                         classes=Config.CLASSES)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        user_data = db.authenticate_user(username, password)
        if user_data:
            user = User(user_data)
            login_user(user, remember=True)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html',
                         college_parent_org=Config.COLLEGE_PARENT_ORG,
                         college_name=Config.COLLEGE_NAME,
                         college_departments=Config.COLLEGE_DEPARTMENTS,
                         college_approvals=Config.COLLEGE_APPROVALS,
                         college_affiliation=Config.COLLEGE_AFFILIATION,
                         college_subtitle=Config.COLLEGE_SUBTITLE)

@app.route('/logout')
@login_required
def logout():
    """Logout user"""
    logout_user()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard to view all student records"""
    # Get branch filter from query parameter
    branch_filter = request.args.get('branch', '')
    
    if branch_filter:
        students = db.get_students_by_branch(branch_filter)
    else:
        students = db.get_all_students()
    
    # Convert dates to dd/mm/yyyy format for display
    for student in students:
        if student['birthdate']:
            try:
                date_obj = datetime.strptime(student['birthdate'], '%Y-%m-%d')
                student['birthdate'] = date_obj.strftime('%d/%m/%Y')
            except:
                pass
    
    total_count = len(students)
    
    return render_template('dashboard.html',
                         college_parent_org=Config.COLLEGE_PARENT_ORG,
                         college_name=Config.COLLEGE_NAME,
                         college_departments=Config.COLLEGE_DEPARTMENTS,
                         college_approvals=Config.COLLEGE_APPROVALS,
                         college_affiliation=Config.COLLEGE_AFFILIATION,
                         college_subtitle=Config.COLLEGE_SUBTITLE,
                         students=students,
                         total_count=total_count,
                         branches=Config.BRANCHES,
                         selected_branch=branch_filter,
                         user=current_user)

# API Endpoints
@app.route('/api/submit-student', methods=['POST'])
def submit_student():
    """API endpoint to submit student data"""
    try:
        data = request.get_json()
        
        # Validate data
        errors = validate_student_data(data)
        if errors:
            return jsonify({
                'success': False,
                'errors': errors
            }), 400
        
        # Add student to database
        result = db.add_student(data)
        
        if result['success']:
            return jsonify({
                'success': True,
                'message': 'Student data submitted successfully!',
                'student_id': result.get('student_id')
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Failed to add student record')
            }), 400
    
    except Exception as e:
        return jsonify({
            'success': False,
            'errors': [f'Server error: {str(e)}']
        }), 500

@app.route('/api/get-students', methods=['GET'])
@login_required
def get_students():
    """API endpoint to get all students"""
    students = db.get_all_students()
    return jsonify({
        'success': True,
        'students': students,
        'count': len(students)
    })

@app.route('/api/search-students', methods=['GET'])
@login_required
def search_students():
    """API endpoint to search students"""
    search_term = request.args.get('q', '').strip()
    if search_term:
        students = db.search_students(search_term)
    else:
        students = db.get_all_students()
    
    return jsonify({
        'success': True,
        'students': students,
        'count': len(students)
    })

@app.route('/api/delete-student/<int:student_id>', methods=['DELETE'])
@login_required
def delete_student(student_id):
    """API endpoint to delete a student record (admin only)"""
    try:
        result = db.delete_student(student_id)
        if result['success']:
            return jsonify({
                'success': True,
                'message': 'Student record deleted successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Failed to delete record')
            }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    import webbrowser
    import threading
    import time
    
    print(f"\n{'='*60}")
    print(f"Student Data Management Application")
    print(f"{Config.COLLEGE_NAME}")
    print(f"{Config.COLLEGE_SUBTITLE}")
    print(f"{'='*60}")
    print(f"\nStarting application...")
    print(f"Database: {Config.DATABASE_PATH}")
    print(f"Total Students: {db.get_student_count()}")
    print(f"\n{'='*60}")
    print(f"\nApplication URL: http://localhost:5000")
    print(f"Opening browser automatically...")
    print(f"\nDO NOT CLOSE THIS WINDOW!")
    print(f"Minimize it and use your browser.")
    print(f"{'='*60}\n")
    
    # Function to open browser after a short delay
    def open_browser():
        time.sleep(2)  # Wait 2 seconds for server to start
        webbrowser.open('http://localhost:5000')
    
    # Start browser opening in background thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run Flask app (debug=False for production)
    app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False)
