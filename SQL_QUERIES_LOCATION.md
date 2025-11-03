# 📊 SQL Queries Location in LMS Application

## Overview
This document shows where SQL queries are being executed in the LMS application.

---

## 1️⃣ User Login - `index.php`

**File**: `LMS/LMS/index.php`

**Lines**: 78-100

**SQL Query**:
```php
$query = "select * from users where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

**What it does**:
- Connects to MySQL database
- Selects all users with matching email
- Verifies password
- Creates session if credentials are correct

**Code Snippet**:
```php
<?php 
    if(isset($_POST['login'])){
        $connection = mysqli_connect("localhost","root","");
        $db = mysqli_select_db($connection,"lms");
        $query = "select * from users where email = '$_POST[email]'";
        $query_run = mysqli_query($connection,$query);
        while ($row = mysqli_fetch_assoc($query_run)) {
            if($row['email'] == $_POST['email']){
                if($row['password'] == $_POST['password']){
                    $_SESSION['name'] =  $row['name'];
                    $_SESSION['email'] =  $row['email'];
                    $_SESSION['id'] =  $row['id'];
                    header("Location: user_dashboard.php");
                }
            }
        }
    }
?>
```

---

## 2️⃣ User Registration - `register.php`

**File**: `LMS/LMS/register.php`

**Lines**: 1-6

**SQL Query**:
```php
$query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
$query_run = mysqli_query($connection,$query);
```

**What it does**:
- Connects to MySQL database
- Inserts new user data into users table
- Redirects to login page

**Code Snippet**:
```php
<?php
    $connection = mysqli_connect("localhost","root","");
    $db = mysqli_select_db($connection,"lms");
    $query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
    $query_run = mysqli_query($connection,$query);
?>
```

---

## 3️⃣ Admin Login - `admin/index.php`

**File**: `LMS/LMS/admin/index.php`

**Lines**: 77-98

**SQL Query**:
```php
$query = "select * from admins where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

**What it does**:
- Connects to MySQL database
- Selects all admins with matching email
- Verifies password
- Creates session if credentials are correct

**Code Snippet**:
```php
<?php 
    if(isset($_POST['login'])){
        $connection = mysqli_connect("localhost","root","");
        $db = mysqli_select_db($connection,"lms");
        $query = "select * from admins where email = '$_POST[email]'";
        $query_run = mysqli_query($connection,$query);
        while ($row = mysqli_fetch_assoc($query_run)) {
            if($row['email'] == $_POST['email']){
                if($row['password'] == $_POST['password']){
                    $_SESSION['name'] =  $row['name'];
                    $_SESSION['email'] =  $row['email'];
                    header("Location: admin_dashboard.php");
                }
            }
        }
    }
?>
```

---

## 📋 Summary Table

| File | Lines | Query Type | Table | Operation |
|------|-------|-----------|-------|-----------|
| index.php | 78-100 | SELECT | users | Login verification |
| register.php | 1-6 | INSERT | users | New user registration |
| admin/index.php | 77-98 | SELECT | admins | Admin login verification |

---

## 🔗 Database Connection Details

**Connection Method**: `mysqli_connect()`

**Connection String**:
```php
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");
```

**Parameters**:
- **Host**: localhost
- **Username**: root
- **Password**: (empty)
- **Database**: lms

---

## 📊 Database Tables Used

1. **users** - Stores user information
   - Columns: id, name, email, password, mobile, address

2. **admins** - Stores admin information
   - Columns: id, name, email, password

---

## ⚠️ Security Notes

**Current Implementation Issues**:
1. ❌ SQL Injection vulnerability (using direct $_POST values)
2. ❌ Passwords stored in plain text (not hashed)
3. ❌ No input validation
4. ❌ No prepared statements

**Recommendations**:
1. ✅ Use prepared statements with parameterized queries
2. ✅ Hash passwords using password_hash()
3. ✅ Validate and sanitize all inputs
4. ✅ Use mysqli_real_escape_string() at minimum

---

## 🎯 Show This to Your Teacher

You can show your teacher:

1. **index.php** - Lines 78-100 (User Login SQL Query)
2. **register.php** - Lines 1-6 (User Registration SQL Query)
3. **admin/index.php** - Lines 77-98 (Admin Login SQL Query)

These are the three main locations where SQL queries are executed in your LMS application.

---

**Created**: 2025-10-27
**Application**: Library Management System (LMS)
**Database**: MySQL
**Language**: PHP with MySQLi

