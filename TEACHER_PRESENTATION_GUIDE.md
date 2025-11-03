# 🎓 Teacher Presentation Guide - SQL Queries in LMS

## What to Show Your Teacher

Your teacher is asking: **"Where are you performing SQL queries?"**

Here's what to show:

---

## 📋 Quick Answer (30 seconds)

**"Sir/Ma'am, SQL queries are executed in 3 main files:**

1. **index.php** (Lines 78-100) - User Login
2. **register.php** (Lines 1-6) - User Registration  
3. **admin/index.php** (Lines 77-98) - Admin Login

**All use MySQLi to connect to MySQL database 'lms'.**"

---

## 📂 Files to Show

### File 1: User Login
**Path**: `LMS/LMS/index.php`  
**Lines**: 78-100

**Show this code**:
```php
$query = "select * from users where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

### File 2: User Registration
**Path**: `LMS/LMS/register.php`  
**Lines**: 1-6

**Show this code**:
```php
$query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
$query_run = mysqli_query($connection,$query);
```

---

### File 3: Admin Login
**Path**: `LMS/LMS/admin/index.php`  
**Lines**: 77-98

**Show this code**:
```php
$query = "select * from admins where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

## 🗂️ Documents Created for You

I've created 4 documents to help you present:

### 1. **SQL_QUERIES_LOCATION.md**
- Detailed explanation of each SQL query
- Line numbers and file paths
- Security notes

### 2. **QUICK_SQL_REFERENCE.md**
- Quick reference guide
- Copy-paste answers for teacher
- File locations

### 3. **SQL_CODE_SNIPPETS.md**
- Complete code snippets
- Step-by-step explanation
- Summary table

### 4. **SHOW_TO_TEACHER.md**
- Direct answers to teacher questions
- What to show and how
- Key points to remember

---

## 🎯 Presentation Steps

### Step 1: Open Files (2 minutes)
1. Open `index.php` → Show lines 78-100
2. Open `register.php` → Show lines 1-6
3. Open `admin/index.php` → Show lines 77-98

### Step 2: Explain Queries (3 minutes)
1. **SELECT query** - Fetches user/admin data
2. **INSERT query** - Adds new user to database
3. **Connection** - Uses MySQLi extension

### Step 3: Show Database (2 minutes)
1. Open MySQL
2. Show database: `lms`
3. Show tables: `users`, `admins`
4. Show sample data

### Step 4: Run Application (2 minutes)
1. Login with credentials
2. Show the query being executed
3. Show the results

---

## 📊 Summary Table to Show

| File | Lines | Query Type | Purpose |
|------|-------|-----------|---------|
| index.php | 78-100 | SELECT | User Login |
| register.php | 1-6 | INSERT | User Registration |
| admin/index.php | 77-98 | SELECT | Admin Login |

---

## 🔑 Key Points to Mention

✅ **Technology Stack**:
- PHP (Server-side scripting)
- MySQLi (Database connection)
- MySQL (Database)
- SQL (Query language)

✅ **Database Details**:
- Database: `lms`
- Tables: `users`, `admins`
- Connection: localhost, root, no password

✅ **Query Types**:
- SELECT - Fetch data
- INSERT - Add data
- WHERE - Filter data

✅ **Functions Used**:
- mysqli_connect() - Connect to database
- mysqli_select_db() - Select database
- mysqli_query() - Execute query
- mysqli_fetch_assoc() - Get results

---

## 💡 Answers to Common Questions

### Q: How many SQL queries are there?
**A**: 3 main queries - 2 SELECT and 1 INSERT

### Q: Which files contain SQL queries?
**A**: index.php, register.php, and admin/index.php

### Q: What database is used?
**A**: MySQL database named 'lms'

### Q: How are queries executed?
**A**: Using MySQLi extension with mysqli_query() function

### Q: What tables are used?
**A**: users table and admins table

### Q: What is the connection string?
**A**: mysqli_connect("localhost","root","")

---

## 🎬 Live Demo Steps

1. **Show Login Page**
   - Open http://127.0.0.1:8000
   - Enter credentials
   - Click Login

2. **Show Query Execution**
   - Open index.php
   - Point to lines 78-100
   - Explain the SELECT query

3. **Show Database**
   - Open MySQL
   - Show users table
   - Show the data that was fetched

4. **Show Registration**
   - Open register.php
   - Point to lines 1-6
   - Explain the INSERT query

---

## 📝 What to Write on Board

```
SQL Queries in LMS:

1. User Login (index.php, lines 78-100)
   SELECT * FROM users WHERE email = ?

2. User Registration (register.php, lines 1-6)
   INSERT INTO users VALUES(...)

3. Admin Login (admin/index.php, lines 77-98)
   SELECT * FROM admins WHERE email = ?

Database: MySQL (lms)
Connection: MySQLi
```

---

## ✅ Checklist Before Presentation

- [ ] Open index.php and show lines 78-100
- [ ] Open register.php and show lines 1-6
- [ ] Open admin/index.php and show lines 77-98
- [ ] Have MySQL open to show database
- [ ] Have application running to show live demo
- [ ] Print or have documents ready
- [ ] Practice explaining the queries

---

## 🎓 Final Answer to Give Teacher

**"Sir/Ma'am, our LMS application performs SQL queries in three main locations:**

1. **User Login** - We use a SELECT query to fetch user data from the 'users' table and verify the password.

2. **User Registration** - We use an INSERT query to add new user data to the 'users' table.

3. **Admin Login** - We use a SELECT query to fetch admin data from the 'admins' table and verify the password.

**All queries are executed using the MySQLi extension in PHP, connecting to the MySQL database named 'lms'. The connection uses localhost as host, 'root' as username, and no password.**"

---

**You're ready to present!** ✅

