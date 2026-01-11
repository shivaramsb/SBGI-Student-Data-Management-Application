# Administrator Guide
## SBGI Student Data Management Application

**For**: System Administrators and Data Managers  
**College**: Sanjay Bhokare Group of Institutes, Miraj

---

## 🔐 Admin Access

### Default Credentials
- **Username**: `admin`
- **Password**: `admin123`

> ⚠️ **Security Recommendation**: Change default password after first login by modifying the database directly or requesting a developer to add a password change feature.

---

## 🎯 Admin Dashboard Features

### 1. View All Students

**Access**: After login, all student records are displayed in a table.

**Columns Shown:**
- Sr. No.
- PRN Number
- ABC ID
- Student Name
- Mother Name
- Branch
- Class
- Student Phone
- Parent Phone
- Email
- Birthdate (DD/MM/YYYY)
- Created At (timestamp)
- Actions (Delete button)

**Total Count**: Displayed at the top of the table

---

### 2. Branch-wise Filtering

**Purpose**: View students from specific engineering branches

**How to Use:**
1. Locate the "Filter by Branch" dropdown
2. Select a branch:
   - All Branches (default - shows everyone)
   - Civil Engineering
   - Computer Engineering
   - Electrical Engineering
   - E&TC Engineering
   - Mechanical Engineering
   - AIML Engineering
   - Electronics and Computer Science Engineering
3. Table updates automatically
4. Student count reflects filtered results

**URL-based Filtering**: 
- Filter links are bookmarkable
- Example: `http://localhost:5000/dashboard?branch=Computer%20Engineering`

---

### 3. Search Functionality

**Purpose**: Quickly find specific students

**Search Fields**: PRN Number, Student Name, Email

**How to Use:**
1. Type in the search box
2. Results filter in real-time
3. Case-insensitive search
4. Works with partial matches

**Examples:**
- Search "ABC12" → Finds all PRNs starting with ABC12
- Search "kumar" → Finds all students with "kumar" in name
- Search "gmail" → Finds all Gmail addresses

---

### 4. Delete Student Records

**Purpose**: Remove incorrect or duplicate entries

**How to Use:**
1. Locate the student record to delete
2. Click the red "Delete" button in the Actions column
3. Confirmation dialog appears: "Are you sure you want to delete [Student Name]?"
4. Click "OK" to confirm or "Cancel" to abort
5. Record is removed immediately
6. Student count updates automatically
7. **No page reload required**

**Important Notes:**
- ⚠️ **Deletion is permanent** - cannot be undone
- ✅ Only administrators can delete records
- ✅ Requires login to access delete function
- 💡 Consider backing up database before bulk deletions

---

### 5. Export to Excel

**Purpose**: Download all student data for offline analysis

**How to Use:**
1. Apply any filters (optional - exports current view)
2. Click "Export to Excel" button
3. File downloads automatically
4. **Filename**: `SBGI_Students_YYYY-MM-DD.xls`

**File Format:**
- Native Excel format (.xls)
- Opens directly in Microsoft Excel
- All columns included
- Proper text formatting (no scientific notation)

**Data Included:**
- All visible columns
- Respects current filters
- Date format: DD/MM/YYYY

**Excel Columns:**
1. Sr. No.
2. PRN Number
3. ABC ID
4. Student Name
5. Mother Name
6. Branch
7. Class
8. Student Phone
9. Parent Phone
10. Email
11. Birthdate
12. Created At

---

## 📊 Data Management

### Database File

**Location**: `students_data.db` (same folder as .exe)

**Backup Procedure:**
1. Close the application completely
2. Copy `students_data.db` to a safe location
3. Include date in backup filename (e.g., `students_data_2026-01-11.db`)
4. Store backups on network drive or external storage

**Restore Procedure:**
1. Close the application
2. Replace `students_data.db` with backup file
3. Restart the application

**Recommended Backup Schedule:**
- Daily backups during high-entry periods
- Weekly backups during normal operation
- Before system updates or maintenance

---

## 🛡️ Data Validation Rules

### PRN Number
- **Length**: 10-14 alphanumeric characters
- **Format**: Letters (A-Z) and numbers (0-9)
- **Uniqueness**: Must be unique across all students
- **Examples**: 
  - ✅ `ABC1234567` (10 chars)
  - ✅ `PRN2024CS0001` (13 chars)
  - ✅ `MIR2026ME12345` (14 chars)
  - ❌ `ABC123` (too short)
  - ❌ `ABC12345678901234` (too long)

### ABC ID
- **Length**: Exactly 12 digits
- **Format**: Numeric only (0-9)
- **Example**: `123456789012`

### Student/Mother Name
- **Length**: 3-100 characters
- **Format**: Alphabets and spaces only
- **Auto-capitalize**: All letters converted to uppercase
- **Example**: Input "ram kumar" → Stored as "RAM KUMAR"

### Phone Numbers
- **Length**: Exactly 10 digits
- **Format**: Numeric only
- **Example**: `9876543210`

### Email
- **Format**: Valid email address
- **Pattern**: `user@domain.com`
- **Examples**: 
  - ✅ `student@example.com`
  - ✅ `ram.kumar123@gmail.com`
  - ❌ `notanemail`

### Birthdate
- **Format**: DD/MM/YYYY
- **Age Limit**: 15-50 years
- **Year Range**: 1900-2026 (current year)
- **Examples**:
  - ✅ `17/02/2008` (age 17)
  - ✅ `01/01/1976` (age 50)
  - ❌ `17/02/2012` (too young - age 13)
  - ❌ `17/02/1974` (too old - age 52)
  - ❌ `17/02/2027` (future year)

---

## ⚙️ Application Management

### Starting the Application

**Method 1: Double-click**
1. Navigate to application folder
2. Double-click `SBGI_Student_Management.exe`
3. Console window opens (do NOT close)
4. Browser opens automatically

**Method 2: Command Line**
```bash
cd "C:\Path\To\Application"
SBGI_Student_Management.exe
```

### Console Window Information

**What it shows:**
- College name and subtitle
- Database location
- Total number of students
- Server status (running on port 5000)

**Important**: 
- ⚠️ DO NOT CLOSE this window
- Minimize it instead
- Closing it shuts down the entire application

### Stopping the Application

**Proper Shutdown:**
1. Close all browser tabs accessing the application
2. Close the console window (or press Ctrl+C)
3. Wait for "Shutdown complete" message

**Force Stop (if needed):**
1. Open Task Manager (Ctrl+Shift+Esc)
2. Find `SBGI_Student_Management.exe`
3. Select and click "End Task"

---

## 🔧 Troubleshooting

### Common Issues

#### "Network error" Message

**Cause**: Server not running or stopped

**Solution**:
1. Check if console window is still open
2. Restart the application
3. Refresh browser (F5)

#### Duplicate PRN Error

**Cause**: PRN already exists in database

**Solution**:
1. Search for existing PRN in dashboard
2. Verify if it's a duplicate entry
3. Delete old entry if it's an error
4. Use different PRN if legitimate

#### Browser Doesn't Open

**Cause**: Default browser issue

**Solution**:
1. Manually open browser
2. Navigate to `http://localhost:5000`
3. Bookmark for future use

#### Port 5000 Already in Use

**Cause**: Another application using port 5000

**Solution**:
1. Close other applications
2. Check Task Manager for other Python processes
3. Restart computer if needed

#### Excel File Won't Open

**Cause**: Excel not installed or file association issue

**Solution**:
1. Install Microsoft Excel or LibreOffice
2. Right-click file → "Open with" → Select Excel
3. File is in .xls format (Excel 2003-compatible)

---

## 📈 Reports and Analytics

### Available Data

**Student Count by Branch:**
1. Use branch filter
2. Note the "Total Students" count for each branch
3. Export filtered data to Excel

**Date-wise Entry:**
- "Created At" column shows when record was added
- Sort by this column in Excel for chronological analysis

**Custom Reports:**
- Export to Excel
- Use Excel pivot tables for custom analysis
- Filter, sort, and analyze as needed

---

## 🔐 Security Best Practices

1. **Keep Database Secure**
   - Regular backups
   - Store in secure location
   - Limit access to authorized personnel

2. **Protect Admin Credentials**
   - Don't share password
   - Change default password
   - Log out when not in use

3. **Monitor Access**
   - Only install on authorized computers
   - Track who has access
   - Report suspicious activity

4. **Data Privacy**
   - Student data is confidential
   - Follow institutional data protection policies
   - Secure exported Excel files

---

## 📞 Support and Maintenance

### Regular Maintenance Tasks

**Daily:**
- Backup database file

**Weekly:**
- Verify data integrity (spot-check records)
- Clear unnecessary or test entries

**Monthly:**
- Archive old database backups
- Review disk space

### Getting Help

**For technical issues:**
- Note exact error message
- Note steps that led to the error
- Contact IT support with details

**For feature requests:**
- Document required functionality
- Submit to development team

---

## 📋 Quick Reference Card

### Admin Login
- URL: `http://localhost:5000/login`
- Username: `admin`
- Password: `admin123`

### Dashboard Actions
- **Filter**: Use dropdown → Select branch
- **Search**: Type in search box → Real-time results
- **Delete**: Click red button → Confirm → Done
- **Export**: Click "Export to Excel" → File downloads

### Validation Summary
- PRN: 10-14 alphanumeric, unique
- ABC ID: 12 digits
- Age: 15-50 years
- Date: DD/MM/YYYY
- Phones: 10 digits

### File Locations
- Database: `students_data.db`
- Executable: `SBGI_Student_Management.exe`
- Exports: Downloads folder

---

**Version:** 1.0  
**Last Updated:** January 2026  
**For**: Sanjay Bhokare Group of Institutes, Miraj
