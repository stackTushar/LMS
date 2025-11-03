# 🚀 Run LMS with Python Server

## Quick Start (2 Steps)

### Step 1: Open PowerShell
1. Press `Win + R`
2. Type: `powershell`
3. Press Enter

### Step 2: Run the Server
```powershell
cd C:\xampp\htdocs\LMS
python run_with_python.py
```

**Expected Output**:
```
======================================================================
LMS - Library Management System (Python Server)
======================================================================

📁 Project directory: C:\xampp\htdocs\LMS
🌐 Server URL: http://localhost:8000

⚠️  WARNING: This is a Python-based server (PHP not installed)
   For full functionality, install PHP from:
   https://windows.php.net/downloads/releases/

📖 Documentation: See NETWORK_ISSUE_SOLUTION.md

Press Ctrl+C to stop the server
======================================================================

✓ Server started on http://localhost:8000
```

---

## Access the Application

### User Login
- **URL**: http://localhost:8000
- **Demo Email**: admin@gmail.com
- **Demo Password**: admin@1234

### Admin Panel
- **URL**: http://localhost:8000/admin/
- **Demo Email**: admin@gmail.com
- **Demo Password**: admin@1234

### User Registration
- **URL**: http://localhost:8000/signup.php

---

## What Works

✅ **Static Files**:
- HTML pages
- CSS stylesheets
- JavaScript files
- Images
- Bootstrap framework

✅ **Pages Served**:
- User login page
- Admin login page
- User registration page
- Static content

❌ **Does NOT Work**:
- PHP code execution
- Database queries
- User authentication
- Form processing
- Dynamic content

---

## To Stop the Server

Press: **Ctrl + C**

You should see:
```
✓ Server stopped
```

---

## Limitations

This Python server is a **temporary solution** because:

1. **No PHP Execution**: Cannot run PHP code
2. **No Database Connection**: Cannot query MySQL
3. **No Authentication**: Cannot verify login credentials
4. **No Form Processing**: Cannot handle form submissions
5. **Static Only**: Serves files as-is

---

## For Full Functionality

You need to install PHP:

1. **Download PHP**:
   - Go to: https://windows.php.net/downloads/releases/
   - Download: `php-8.1.26-nts-Win32-vs16-x64.zip`

2. **Extract to C:\php**:
   - Right-click ZIP
   - Select "Extract All..."
   - Extract to: `C:\php`

3. **Verify Installation**:
   ```powershell
   php -v
   ```

4. **Start PHP Server**:
   ```powershell
   cd C:\xampp\htdocs\LMS
   php -S localhost:8000
   ```

---

## Troubleshooting

### Issue: "python: The term 'python' is not recognized"

**Solution**:
```powershell
# Use full path
C:\Users\gupta\AppData\Local\Programs\Python\Python310\python.exe run_with_python.py

# Or add Python to PATH
```

### Issue: "Port 8000 already in use"

**Solution**:
```powershell
# Use different port
python -m http.server 8001
```

### Issue: Browser won't open automatically

**Solution**:
1. Manually open: http://localhost:8000
2. Or check console for the URL

### Issue: "ModuleNotFoundError"

**Solution**:
```powershell
# Make sure Python is installed
python --version

# Should show: Python 3.x.x
```

---

## Alternative: Use Node.js Server

If you prefer Node.js:

```powershell
cd C:\xampp\htdocs\LMS
npm install -g http-server
http-server -p 8000
```

---

## Next Steps

1. **View the application** using Python server
2. **Contact IT** to fix network restrictions
3. **Download PHP** once network is fixed
4. **Install PHP** to `C:\php`
5. **Run PHP server** for full functionality
6. **Set up database** with MySQL
7. **Test login** with demo credentials

---

## Support

For issues:
1. Check `NETWORK_ISSUE_SOLUTION.md`
2. Check `INSTALLATION_STATUS.md`
3. Verify Python is installed: `python --version`
4. Verify port 8000 is available: `netstat -ano | findstr "8000"`

---

**Status**: ✅ Ready to run
**Command**: `python run_with_python.py`
**Access**: http://localhost:8000
**Limitation**: Static files only (no PHP execution)

