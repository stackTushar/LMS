# 🚀 LMS - START HERE

## What You Have

Your system is already configured with:
- ✅ **MySQL 9.1** running on port 3307
- ✅ **XAMPP** with project at `C:\xampp\htdocs\LMS`
- ✅ **MySQL Workbench** for database management
- ⚠️ **PHP** - Needs to be installed

## 3-Step Quick Start

### Step 1️⃣: Install PHP (5 minutes)

**Option A: Automatic (Recommended)**
```powershell
cd C:\xampp\htdocs\LMS
.\install_php.ps1
```

**Option B: Manual**
1. Go to https://www.php.net/downloads
2. Download "Windows builds" → "VS16 x64 Non Thread Safe"
3. Extract to `C:\php`

### Step 2️⃣: Set Up Database (5 minutes)

**Using MySQL Workbench (Easiest)**
1. Open: `C:\Program Files\MySQL\MySQL Workbench 8.0 CE\MySQLWorkbench.exe`
2. Create connection:
   - Host: `localhost`
   - Port: `3307`
   - User: `root`
3. Open file: `C:\xampp\htdocs\LMS\lms.sql`
4. Click Execute (⚡ icon)

### Step 3️⃣: Start the Server (1 minute)

```powershell
cd C:\xampp\htdocs\LMS
php -S localhost:8000
```

Then open: **http://localhost:8000**

---

## 🔑 Login Credentials

### Admin
- Email: `admin@gmail.com`
- Password: `admin@1234`

### User
- Register at: http://localhost:8000/signup.php

---

## 📚 Documentation

- **README.md** - Full project documentation
- **QUICK_START.md** - Quick setup guide
- **SETUP_INSTRUCTIONS.md** - Detailed setup options
- **RUN_PROJECT.bat** - Batch file to run project

---

## ⚠️ Important Notes

1. **MySQL Port**: Uses non-standard port **3307** (not 3306)
2. **PHP Connection**: PHP files already configured for port 3307
3. **Database**: Will be created when you run the SQL script

---

## 🆘 Troubleshooting

### PHP Not Found
```powershell
# Use full path if PHP not in PATH:
C:\php\php.exe -S localhost:8000
```

### MySQL Connection Error
```powershell
# Check if MySQL is running:
Get-Process mysqld

# Check port 3307:
netstat -ano | findstr "3307"
```

### Port 8000 Already in Use
```powershell
php -S localhost:8001
```

---

## ✨ Features

- User Registration & Login
- Admin Dashboard
- Book Management
- Author Management
- Category Management
- Book Issue & Return Tracking
- User Profile Management

---

## 📞 Need Help?

1. Check **SETUP_INSTRUCTIONS.md** for detailed steps
2. Verify MySQL is running on port 3307
3. Ensure PHP is installed and accessible
4. Check database connection in PHP files

---

**Ready to go! Follow the 3 steps above to get started.** 🎉

