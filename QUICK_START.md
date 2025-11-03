# LMS - Quick Start Guide

## 🚀 Fastest Way to Run the Project

### Prerequisites Check
- ✅ MySQL 9.1 is installed at `C:\Program Files\MySQL\MySQL Server 9.1`
- ✅ MySQL is running on port 3307
- ✅ XAMPP is installed at `C:\xampp`
- ✅ Project is at `C:\xampp\htdocs\LMS`
- ⚠️ PHP needs to be installed or downloaded

---

## Step 1: Download PHP (if not installed)

### Option A: Download PHP Portable
1. Go to https://www.php.net/downloads
2. Download "Windows builds" → "VS16 x64 Non Thread Safe"
3. Extract to `C:\php`
4. Add to PATH or use full path

### Option B: Use XAMPP PHP
If XAMPP has PHP installed, find it and use the full path

---

## Step 2: Set Up Database

### Using MySQL Workbench (Easiest)
1. Open MySQL Workbench:
   ```powershell
   "C:\Program Files\MySQL\MySQL Workbench 8.0 CE\MySQLWorkbench.exe"
   ```
2. Create new connection:
   - Name: `LMS`
   - Host: `localhost`
   - Port: `3307`
   - User: `root`
3. Open SQL script: `C:\xampp\htdocs\LMS\lms.sql`
4. Execute the script

---

## Step 3: Update PHP Connection Strings

Edit these files and change:
```php
$connection = mysqli_connect("localhost","root","");
```

To:
```php
$connection = mysqli_connect("localhost","root","","lms",3307);
```

Files to update:
- `C:\xampp\htdocs\LMS\index.php` (line 80)
- `C:\xampp\htdocs\LMS\signup.php`
- `C:\xampp\htdocs\LMS\admin\index.php`
- `C:\xampp\htdocs\LMS\admin\functions.php`

---

## Step 4: Start PHP Server

```powershell
cd C:\xampp\htdocs\LMS
php -S localhost:8000
```

Or if PHP is not in PATH:
```powershell
cd C:\xampp\htdocs\LMS
C:\php\php.exe -S localhost:8000
```

---

## Step 5: Open in Browser

- **User Login**: http://localhost:8000
- **Admin Login**: http://localhost:8000/admin/index.php

---

## Default Credentials

### Admin Account
- **Email**: admin@gmail.com
- **Password**: admin@1234

### User Account
- Register new account at: http://localhost:8000/signup.php

---

## Troubleshooting

### "PHP command not found"
- Download PHP from https://www.php.net/downloads
- Extract to `C:\php`
- Use full path: `C:\php\php.exe -S localhost:8000`

### "Can't connect to MySQL"
- Verify MySQL is running: `Get-Process mysqld`
- Check port 3307: `netstat -ano | findstr "3307"`
- Verify connection string uses port 3307

### "Port 8000 already in use"
- Use different port: `php -S localhost:8001`

### "Access denied for user 'root'"
- MySQL root has no password by default
- Use empty password in connection string
- Or set password: `mysqladmin -u root -P 3307 password "newpass"`

---

## Project Structure

```
LMS/
├── index.php                 # User login
├── signup.php               # User registration
├── user_dashboard.php       # User dashboard
├── admin/
│   ├── index.php           # Admin login
│   ├── admin_dashboard.php # Admin panel
│   ├── manage_book.php     # Book management
│   ├── manage_author.php   # Author management
│   ├── manage_cat.php      # Category management
│   └── functions.php       # Database functions
├── bootstrap-4.4.1/        # Bootstrap CSS/JS
└── lms.sql                 # Database schema
```

---

## Features

✅ User Registration & Login
✅ Admin Panel
✅ Book Management
✅ Author Management
✅ Category Management
✅ Book Issue & Return Tracking
✅ User Profile Management
✅ Password Change

---

## Need Help?

See `SETUP_INSTRUCTIONS.md` for detailed setup options

