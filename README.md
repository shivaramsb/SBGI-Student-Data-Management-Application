# SBGI Student Data Management Application

**Offline Desktop Application for Student Data Entry and Management**

Developed for **Shri Ambabai Talim Sanstha's Sanjay Bhokare Group of Institutes, Miraj**

---

## 📋 Overview

A standalone Windows desktop application for managing student data offline. No internet connection required. All data is stored locally in a secure SQLite database.

## ✨ Key Features

### Student Data Entry
- **Comprehensive Form Validation**
  - PRN Number: 10-14 alphanumeric characters, must be unique
  - ABC ID: Exactly 12 digits
  - Names: Auto-capitalized, alphabets only
  - Phone Numbers: 10 digits (student & parent)
  - Email: Valid email format
  - Birthdate: DD/MM/YYYY format, age 15-50 years

- **Real-time Validation**
  - Instant feedback on all fields
  - Auto-formatting for birthdate (slashes added automatically)
  - Duplicate PRN detection with clear error messages

### Admin Dashboard
- **Access Control**: Login required (default: admin/admin123)
- **Data Display**: Sortable table with all student records
- **Branch Filtering**: Filter students by engineering branch
- **Search**: Real-time search by PRN, name, or email
- **Delete Records**: Remove student records with confirmation
- **Excel Export**: Download data as native Excel file (.xls)

### Professional Branding
- Official SBGI letterhead on all pages
- College logo (left) and NAAC accreditation badge (right)
- Complete institutional details displayed

## 🚀 Installation & Usage

### For End Users (No Python Required)

1. **Run the Application**
   - Double-click `SBGI_Student_Management.exe`
   - Browser opens automatically to http://localhost:5000
   - **DO NOT close the black console window** - minimize it

2. **Enter Student Data**
   - Fill all required fields (marked with *)
   - Submit the form
   - Success message confirms data saved

3. **Access Admin Dashboard**
   - Click "Admin Login"
   - Enter credentials: `admin` / `admin123`
   - View, filter, search, delete, or export student data

4. **Exit**
   - Close browser tab
   - Close the black console window

### For Developers

**Requirements:**
- Python 3.8+
- pip (Python package manager)

**Setup:**
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

**Build Executable:**
```bash
pyinstaller --clean build.spec
```

Executable will be in `dist\SBGI_Student_Management.exe`

## 📊 Data Storage

- **Database**: SQLite3 (`students_data.db`)
- **Location**: Same directory as the executable
- **Backup**: Simply copy the `.db` file

## 🔒 Security

- Password hashing for admin accounts
- Login required for dashboard access
- SQL injection prevention
- Client and server-side validation
- Unique PRN constraint in database

## 📝 Validation Rules

| Field | Format | Rules |
|-------|--------|-------|
| PRN Number | Alphanumeric | 10-14 characters, unique |
| ABC ID | Numeric | Exactly 12 digits |
| Student Name | Text | 3-100 characters, auto-uppercase |
| Mother Name | Text | 3-100 characters, auto-uppercase |
| Branch | Dropdown | 7 engineering branches |
| Class | Dropdown | First/Second/Third/Final Year |
| Phones | Numeric | Exactly 10 digits |
| Email | Email | Valid email format |
| Birthdate | DD/MM/YYYY | Age 15-50, year 1900-2026 |

## 🎓 Available Branches

- Civil Engineering
- Computer Engineering
- Electrical Engineering
- E&TC Engineering
- Mechanical Engineering
- AIML Engineering
- Electronics and Computer Science Engineering

## 🛠️ Technical Stack

**Backend:**
- Python 3.12
- Flask (web framework)
- Flask-Login (authentication)
- SQLite3 (database)
- Werkzeug (password hashing)

**Frontend:**
- HTML5, CSS3
- Vanilla JavaScript
- Excel XML export

**Packaging:**
- PyInstaller (desktop application)

## 📁 Project Structure

```
Students Information/
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── database.py               # Database operations
├── templates/                # HTML templates
│   ├── index.html           # Student entry form
│   ├── login.html           # Admin login
│   └── dashboard.html       # Admin dashboard
├── static/                   # Static assets
│   ├── css/style.css        # Styling
│   ├── js/
│   │   ├── validation.js    # Form validation
│   │   └── dashboard.js     # Dashboard functions
│   └── images/              # Logos and badges
├── dist/                     # Built executable
└── students_data.db         # SQLite database (auto-created)
```

## ⚠️ Important Notes

1. **Database Location**: Always created in the same folder as the .exe
2. **Browser Auto-Open**: Application opens browser automatically
3. **Console Window**: Do NOT close - minimize it instead
4. **Port**: Uses port 5000 (ensure it's not in use)
5. **Data Backup**: Regular backups recommended (copy .db file)

## 🆘 Troubleshooting

**"Network error" when submitting:**
- Ensure the console window is still running
- Check if port 5000 is available
- Try restarting the application

**Browser doesn't open:**
- Manually navigate to http://localhost:5000
- Check your default browser settings

**Duplicate PRN error:**
- PRN numbers must be unique
- Check existing records in dashboard

**Age validation error:**
- Student must be 15-50 years old
- Use DD/MM/YYYY format
- Year must be 1900-2026

## 📞 Support

For technical support or questions, contact your IT administrator.

## 📄 License

Proprietary software developed for Sanjay Bhokare Group of Institutes, Miraj.

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Developed for:** Sanjay Bhokare Group of Institutes, Miraj
