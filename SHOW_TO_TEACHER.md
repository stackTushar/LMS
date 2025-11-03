# 📚 Show This to Your Teacher - SQL Queries in LMS

## Quick Answer

**"SQL queries are executed in 3 main files:"**

---

## 1️⃣ User Login - `index.php`

**Location**: Lines 78-100

**SQL Query**:
```sql
SELECT * FROM users WHERE email = 'user@example.com'
```

**What it does**:
- Fetches user data from database
- Verifies password
- Creates user session

**Code**:
```php
$query = "select * from users where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

## 2️⃣ User Registration - `register.php`

**Location**: Lines 1-6

**SQL Query**:
```sql
INSERT INTO users VALUES('', 'Name', 'email@example.com', 'password', 9876543210, 'Address')
```

**What it does**:
- Inserts new user into database
- Stores name, email, password, mobile, address

**Code**:
```php
$query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
$query_run = mysqli_query($connection,$query);
```

---

## 3️⃣ Admin Login - `admin/index.php`

**Location**: Lines 77-98

**SQL Query**:
```sql
SELECT * FROM admins WHERE email = 'admin@example.com'
```

**What it does**:
- Fetches admin data from database
- Verifies password
- Creates admin session

**Code**:
```php
$query = "select * from admins where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

## Database Details

**Database Name**: `lms`

**Tables**:
1. **users** - Stores user information
2. **admins** - Stores admin information

**Connection**:
```php
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");
```

---

## How to Show Your Teacher

### Method 1: Show Files Directly
1. Open `index.php` → Point to lines 78-100
2. Open `register.php` → Point to lines 1-6
3. Open `admin/index.php` → Point to lines 77-98

### Method 2: Show Database
1. Open MySQL
2. Show database: `lms`
3. Show tables: `users`, `admins`
4. Show sample data

### Method 3: Run the Application
1. Login with credentials
2. Show the database query being executed
3. Show the results in the application

---

## What Your Teacher Might Ask

### Q: Where are SQL queries executed?
**A**: In three files - index.php, register.php, and admin/index.php

### Q: What type of queries are used?
**A**: SELECT queries for login and INSERT query for registration

### Q: Which database is used?
**A**: MySQL database named 'lms'

### Q: How are queries executed?
**A**: Using MySQLi extension with mysqli_query() function

### Q: What tables are used?
**A**: Two tables - 'users' and 'admins'

---

## File Structure

```
LMS/
├── index.php
│   └── SQL Query: SELECT * FROM users (Lines 78-100)
├── register.php
│   └── SQL Query: INSERT INTO users (Lines 1-6)
└── admin/
    └── index.php
        └── SQL Query: SELECT * FROM admins (Lines 77-98)
```

---

## Key Points to Remember

✅ **Three SQL queries total**
- 2 SELECT queries (for login)
- 1 INSERT query (for registration)

✅ **Database connection**
- Host: localhost
- Username: root
- Database: lms

✅ **MySQLi functions used**
- mysqli_connect()
- mysqli_select_db()
- mysqli_query()
- mysqli_fetch_assoc()

✅ **Security notes**
- Currently vulnerable to SQL injection
- Passwords not hashed
- Should use prepared statements

---

## Copy-Paste Answer for Teacher

**"Sir/Ma'am, SQL queries in our LMS application are executed in three main files:**

1. **index.php (Lines 78-100)** - User Login
   - Query: `SELECT * FROM users WHERE email = ?`
   - Fetches user data and verifies credentials

2. **register.php (Lines 1-6)** - User Registration
   - Query: `INSERT INTO users VALUES(...)`
   - Adds new user to database

3. **admin/index.php (Lines 77-98)** - Admin Login
   - Query: `SELECT * FROM admins WHERE email = ?`
   - Fetches admin data and verifies credentials

**All queries use MySQLi extension to connect to MySQL database 'lms' with username 'root' and no password.**"

---

**You're ready to present!** ✅

