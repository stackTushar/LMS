# 📚 LMS Application - SQL Queries Documentation

## Quick Summary

**Where are SQL queries performed?**

SQL queries are executed in **3 main files**:

| # | File | Lines | Query Type | Purpose |
|---|------|-------|-----------|---------|
| 1 | `index.php` | 78-100 | SELECT | User Login |
| 2 | `register.php` | 1-6 | INSERT | User Registration |
| 3 | `admin/index.php` | 77-98 | SELECT | Admin Login |

---

## 1. User Login Query

**File**: `LMS/LMS/index.php`  
**Lines**: 78-100

```php
// Database Connection
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");

// SQL Query
$query = "select * from users where email = '$_POST[email]'";

// Execute Query
$query_run = mysqli_query($connection,$query);

// Process Results
while ($row = mysqli_fetch_assoc($query_run)) {
    if($row['email'] == $_POST['email']){
        if($row['password'] == $_POST['password']){
            $_SESSION['name'] = $row['name'];
            $_SESSION['email'] = $row['email'];
            $_SESSION['id'] = $row['id'];
            header("Location: user_dashboard.php");
        }
    }
}
```

**SQL Query**: `SELECT * FROM users WHERE email = 'user@example.com'`

---

## 2. User Registration Query

**File**: `LMS/LMS/register.php`  
**Lines**: 1-6

```php
// Database Connection
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");

// SQL Query
$query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";

// Execute Query
$query_run = mysqli_query($connection,$query);
```

**SQL Query**: `INSERT INTO users VALUES('', 'Name', 'email@example.com', 'password', 9876543210, 'Address')`

---

## 3. Admin Login Query

**File**: `LMS/LMS/admin/index.php`  
**Lines**: 77-98

```php
// Database Connection
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");

// SQL Query
$query = "select * from admins where email = '$_POST[email]'";

// Execute Query
$query_run = mysqli_query($connection,$query);

// Process Results
while ($row = mysqli_fetch_assoc($query_run)) {
    if($row['email'] == $_POST['email']){
        if($row['password'] == $_POST['password']){
            $_SESSION['name'] = $row['name'];
            $_SESSION['email'] = $row['email'];
            header("Location: admin_dashboard.php");
        }
    }
}
```

**SQL Query**: `SELECT * FROM admins WHERE email = 'admin@example.com'`

---

## Database Information

**Database Name**: `lms`

**Tables**:

### users table
```
Columns: id, name, email, password, mobile, address
```

### admins table
```
Columns: id, name, email, password
```

**Connection Details**:
- Host: `localhost`
- Username: `root`
- Password: (empty)
- Database: `lms`

---

## MySQLi Functions Used

| Function | Purpose |
|----------|---------|
| `mysqli_connect()` | Connect to MySQL server |
| `mysqli_select_db()` | Select database |
| `mysqli_query()` | Execute SQL query |
| `mysqli_fetch_assoc()` | Fetch results as associative array |

---

## Query Summary

### SELECT Queries (2)
- **User Login**: Fetch user data and verify credentials
- **Admin Login**: Fetch admin data and verify credentials

### INSERT Queries (1)
- **User Registration**: Add new user to database

---

## File Structure

```
LMS/
├── index.php
│   └── SQL Query: SELECT * FROM users (Lines 78-100)
│
├── register.php
│   └── SQL Query: INSERT INTO users (Lines 1-6)
│
└── admin/
    └── index.php
        └── SQL Query: SELECT * FROM admins (Lines 77-98)
```

---

## How Queries Work

### 1. User Login Flow
```
User enters email & password
    ↓
Form submits to index.php
    ↓
PHP connects to MySQL
    ↓
SELECT query fetches user data
    ↓
Password verification
    ↓
Session created
    ↓
Redirect to dashboard
```

### 2. User Registration Flow
```
User fills registration form
    ↓
Form submits to register.php
    ↓
PHP connects to MySQL
    ↓
INSERT query adds user to database
    ↓
Success message
    ↓
Redirect to login
```

### 3. Admin Login Flow
```
Admin enters email & password
    ↓
Form submits to admin/index.php
    ↓
PHP connects to MySQL
    ↓
SELECT query fetches admin data
    ↓
Password verification
    ↓
Session created
    ↓
Redirect to dashboard
```

---

## Security Notes

⚠️ **Current Implementation Issues**:
1. SQL Injection vulnerability (direct $_POST values)
2. Passwords stored in plain text
3. No input validation
4. No prepared statements

✅ **Recommendations**:
1. Use prepared statements
2. Hash passwords with password_hash()
3. Validate and sanitize inputs
4. Use mysqli_real_escape_string()

---

## Documents Available

1. **SQL_QUERIES_LOCATION.md** - Detailed explanation
2. **QUICK_SQL_REFERENCE.md** - Quick reference
3. **SQL_CODE_SNIPPETS.md** - Code examples
4. **SHOW_TO_TEACHER.md** - Direct answers
5. **TEACHER_PRESENTATION_GUIDE.md** - Presentation guide

---

## Quick Answer for Teacher

**"Sir/Ma'am, SQL queries in our LMS are executed in three files:**

1. **index.php (Lines 78-100)** - User Login using SELECT query
2. **register.php (Lines 1-6)** - User Registration using INSERT query
3. **admin/index.php (Lines 77-98)** - Admin Login using SELECT query

**All queries connect to MySQL database 'lms' using MySQLi extension.**"

---

**Created**: 2025-10-27  
**Application**: Library Management System (LMS)  
**Database**: MySQL  
**Language**: PHP with MySQLi

