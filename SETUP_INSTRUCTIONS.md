# LMS (Library Management System) - Setup Instructions

## System Requirements

- PHP 7.2 or higher
- MySQL 5.7+ or MariaDB 10.3+
- Web Server (Apache, Nginx, or PHP built-in server)

## Current System Status

- **MySQL**: Installed at `C:\Program Files\MySQL\MySQL Server 9.1`
- **MySQL Port**: 3307 (non-standard port)
- **XAMPP**: Installed at `C:\xampp`
- **Project Location**: `C:\xampp\htdocs\LMS`

## Setup Steps

### Option A: Using MySQL Workbench (Recommended - GUI Method)

#### Step 1: Open MySQL Workbench

1. Open MySQL Workbench from Start Menu or run:
   ```powershell
   "C:\Program Files\MySQL\MySQL Workbench 8.0 CE\MySQLWorkbench.exe"
   ```

#### Step 2: Create Connection

1. Click "+" to create a new connection
2. Connection Name: `LMS`
3. Hostname: `localhost`
4. Port: `3307`
5. Username: `root`
6. Click "Store in Vault" and enter password (or leave empty if no password set)
7. Click "Test Connection"

#### Step 3: Create Database

1. In Workbench, go to File → Open SQL Script
2. Select `C:\xampp\htdocs\LMS\lms.sql`
3. Click Execute (lightning bolt icon)
4. The database and tables will be created

#### Step 4: Update PHP Files

Edit these files to use port 3307:

- `C:\xampp\htdocs\LMS\index.php`
- `C:\xampp\htdocs\LMS\signup.php`
- `C:\xampp\htdocs\LMS\admin\index.php`

Find this line:

```php
$connection = mysqli_connect("localhost","root","");
```

Replace with:

```php
$connection = mysqli_connect("localhost","root","","lms",3307);
```

#### Step 5: Start PHP Server

```powershell
cd C:\xampp\htdocs\LMS
php -S localhost:8000
```

#### Step 6: Access Application

- **User Login**: `http://localhost:8000`
- **Admin Login**: `http://localhost:8000/admin/index.php`

---

### Option B: Using PowerShell Script (Automated Method)

#### Step 1: Run Setup Script

```powershell
cd C:\xampp\htdocs\LMS
.\setup.ps1 -MySQLPassword "root123" -PHPPort 8000
```

#### Step 2: Start PHP Server

```powershell
cd C:\xampp\htdocs\LMS
php -S localhost:8000
```

#### Step 3: Access Application

- **User Login**: `http://localhost:8000`
- **Admin Login**: `http://localhost:8000/admin/index.php`

---

### Option C: Manual Command Line Setup

#### Step 1: Set MySQL Root Password

```powershell
$mysqladminPath = 'C:\Program Files\MySQL\MySQL Server 9.1\bin\mysqladmin.exe'
& $mysqladminPath -u root -P 3307 password "root123"
```

#### Step 2: Create Database

```powershell
$mysqlPath = 'C:\Program Files\MySQL\MySQL Server 9.1\bin\mysql.exe'
& $mysqlPath -u root -P 3307 -p"root123" -e "CREATE DATABASE IF NOT EXISTS lms;"
```

#### Step 3: Import Schema

```powershell
$mysqlPath = 'C:\Program Files\MySQL\MySQL Server 9.1\bin\mysql.exe'
Get-Content "C:\xampp\htdocs\LMS\lms.sql" | & $mysqlPath -u root -P 3307 -p"root123" lms
```

#### Step 4: Update PHP Files

Edit the connection strings in PHP files to use port 3307 and password

#### Step 5: Start PHP Server

```powershell
cd C:\xampp\htdocs\LMS
php -S localhost:8000
```

#### Step 6: Access Application

- **User Login**: `http://localhost:8000`
- **Admin Login**: `http://localhost:8000/admin/index.php`

### Default Credentials

**Admin:**

- Email: `admin@gmail.com`
- Password: `admin@1234`

**User:**

- Register a new account at: `http://localhost:8000/signup.php`

## Troubleshooting

### MySQL Connection Error

If you get "Can't connect to MySQL server":

1. Verify MySQL is running: `Get-Process mysqld`
2. Check the port is 3307: `netstat -ano | findstr "3307"`
3. Ensure you're using the correct password

### PHP Not Found

If PHP is not recognized:

1. Install PHP from https://www.php.net/downloads
2. Add PHP to your system PATH
3. Or use the full path: `C:\path\to\php.exe -S localhost:8000`

### Port Already in Use

If port 8000 is already in use:

```powershell
php -S localhost:8001
```

## Project Structure

```
LMS/
├── index.php                 # User login page
├── signup.php               # User registration
├── user_dashboard.php       # User dashboard
├── admin/                   # Admin panel
│   ├── index.php           # Admin login
│   ├── admin_dashboard.php # Admin dashboard
│   ├── manage_book.php     # Book management
│   ├── manage_author.php   # Author management
│   └── ...
├── bootstrap-4.4.1/        # Bootstrap CSS/JS
└── lms.sql                 # Database schema
```

## Features

- User registration and login
- Admin panel for managing books, authors, and categories
- Book issue and return tracking
- User profile management
- Password change functionality
