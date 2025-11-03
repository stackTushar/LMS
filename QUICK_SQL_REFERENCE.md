# 🚀 Quick SQL Queries Reference - Show to Teacher

## Where are SQL Queries Executed?

### 1. **User Login** 
📁 **File**: `index.php`  
📍 **Lines**: 78-100

```php
$query = "select * from users where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

### 2. **User Registration**
📁 **File**: `register.php`  
📍 **Lines**: 1-6

```php
$query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
$query_run = mysqli_query($connection,$query);
```

---

### 3. **Admin Login**
📁 **File**: `admin/index.php`  
📍 **Lines**: 77-98

```php
$query = "select * from admins where email = '$_POST[email]'";
$query_run = mysqli_query($connection,$query);
```

---

## Database Connection

```php
$connection = mysqli_connect("localhost","root","");
$db = mysqli_select_db($connection,"lms");
```

**Details**:
- Host: `localhost`
- Username: `root`
- Password: (empty)
- Database: `lms`

---

## Tables Used

| Table | Purpose | Columns |
|-------|---------|---------|
| **users** | Store user data | id, name, email, password, mobile, address |
| **admins** | Store admin data | id, name, email, password |

---

## Query Types

| Type | File | Purpose |
|------|------|---------|
| **SELECT** | index.php | Fetch user for login |
| **INSERT** | register.php | Add new user |
| **SELECT** | admin/index.php | Fetch admin for login |

---

## How to Show Your Teacher

### Step 1: Open the Files
1. Open `index.php` → Show lines 78-100
2. Open `register.php` → Show lines 1-6
3. Open `admin/index.php` → Show lines 77-98

### Step 2: Explain the Flow
1. **User enters email and password**
2. **Form submits to PHP file**
3. **PHP connects to MySQL database**
4. **SQL query executes**
5. **Results are processed**
6. **User is logged in or error shown**

### Step 3: Show the Database
1. Open MySQL
2. Show database: `lms`
3. Show tables: `users`, `admins`
4. Show sample data

---

## Key Points to Mention

✅ **What we're doing**:
- Connecting to MySQL database
- Executing SQL queries
- Processing results
- Managing user sessions

✅ **Technologies used**:
- PHP (Server-side scripting)
- MySQLi (Database connection)
- SQL (Database queries)
- Sessions (User tracking)

✅ **Security considerations**:
- Input validation needed
- Password hashing recommended
- Prepared statements should be used
- SQL injection prevention

---

## Quick Copy-Paste for Teacher

**"Sir/Ma'am, SQL queries are executed in three main files:**

1. **index.php (Lines 78-100)** - User Login Query
   - SELECT query to fetch user from database
   
2. **register.php (Lines 1-6)** - User Registration Query
   - INSERT query to add new user to database
   
3. **admin/index.php (Lines 77-98)** - Admin Login Query
   - SELECT query to fetch admin from database

**All queries connect to MySQL database 'lms' and use MySQLi extension.**"

---

## File Locations

```
LMS/
├── index.php (User Login - SQL Query at lines 78-100)
├── register.php (User Registration - SQL Query at lines 1-6)
└── admin/
    └── index.php (Admin Login - SQL Query at lines 77-98)
```

---

**Ready to show your teacher!** ✅

