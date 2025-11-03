# 💻 SQL Code Snippets - Show to Teacher

## 1. User Login SQL Query

**File**: `index.php`  
**Lines**: 78-100

### Complete Code:
```php
<?php 
    if(isset($_POST['login'])){
        // Step 1: Connect to MySQL
        $connection = mysqli_connect("localhost","root","");
        
        // Step 2: Select Database
        $db = mysqli_select_db($connection,"lms");
        
        // Step 3: Write SQL Query
        $query = "select * from users where email = '$_POST[email]'";
        
        // Step 4: Execute Query
        $query_run = mysqli_query($connection,$query);
        
        // Step 5: Process Results
        while ($row = mysqli_fetch_assoc($query_run)) {
            if($row['email'] == $_POST['email']){
                if($row['password'] == $_POST['password']){
                    // Step 6: Create Session
                    $_SESSION['name'] =  $row['name'];
                    $_SESSION['email'] =  $row['email'];
                    $_SESSION['id'] =  $row['id'];
                    
                    // Step 7: Redirect to Dashboard
                    header("Location: user_dashboard.php");
                }
                else{
                    echo "Wrong Password !!";
                }
            }
        }
    }
?>
```

### SQL Query Only:
```sql
SELECT * FROM users WHERE email = 'user@example.com'
```

---

## 2. User Registration SQL Query

**File**: `register.php`  
**Lines**: 1-6

### Complete Code:
```php
<?php
    // Step 1: Connect to MySQL
    $connection = mysqli_connect("localhost","root","");
    
    // Step 2: Select Database
    $db = mysqli_select_db($connection,"lms");
    
    // Step 3: Write SQL Query
    $query = "insert into users values('','$_POST[name]','$_POST[email]','$_POST[password]',$_POST[mobile],'$_POST[address]')";
    
    // Step 4: Execute Query
    $query_run = mysqli_query($connection,$query);
?>
```

### SQL Query Only:
```sql
INSERT INTO users VALUES('', 'John Doe', 'john@example.com', 'password123', 9876543210, 'Address')
```

---

## 3. Admin Login SQL Query

**File**: `admin/index.php`  
**Lines**: 77-98

### Complete Code:
```php
<?php 
    if(isset($_POST['login'])){
        // Step 1: Connect to MySQL
        $connection = mysqli_connect("localhost","root","");
        
        // Step 2: Select Database
        $db = mysqli_select_db($connection,"lms");
        
        // Step 3: Write SQL Query
        $query = "select * from admins where email = '$_POST[email]'";
        
        // Step 4: Execute Query
        $query_run = mysqli_query($connection,$query);
        
        // Step 5: Process Results
        while ($row = mysqli_fetch_assoc($query_run)) {
            if($row['email'] == $_POST['email']){
                if($row['password'] == $_POST['password']){
                    // Step 6: Create Session
                    $_SESSION['name'] =  $row['name'];
                    $_SESSION['email'] =  $row['email'];
                    
                    // Step 7: Redirect to Dashboard
                    header("Location: admin_dashboard.php");
                }
                else{
                    echo "Wrong Password !!";
                }
            }
        }
    }
?>
```

### SQL Query Only:
```sql
SELECT * FROM admins WHERE email = 'admin@example.com'
```

---

## Database Connection Code

```php
// Connect to MySQL Server
$connection = mysqli_connect("localhost","root","");

// Select Database
$db = mysqli_select_db($connection,"lms");

// Execute Query
$query_run = mysqli_query($connection,$query);

// Fetch Results
$row = mysqli_fetch_assoc($query_run);
```

---

## Summary Table

| Operation | File | Query Type | SQL |
|-----------|------|-----------|-----|
| User Login | index.php | SELECT | `SELECT * FROM users WHERE email = ?` |
| User Register | register.php | INSERT | `INSERT INTO users VALUES(...)` |
| Admin Login | admin/index.php | SELECT | `SELECT * FROM admins WHERE email = ?` |

---

## What to Tell Your Teacher

**"Sir/Ma'am, here are the three main SQL queries in our LMS:**

1. **User Login Query** (index.php, lines 78-100)
   - Uses SELECT to fetch user from database
   - Verifies email and password
   - Creates session if credentials match

2. **User Registration Query** (register.php, lines 1-6)
   - Uses INSERT to add new user to database
   - Stores name, email, password, mobile, address

3. **Admin Login Query** (admin/index.php, lines 77-98)
   - Uses SELECT to fetch admin from database
   - Verifies email and password
   - Creates session if credentials match

**All queries use MySQLi extension to connect to MySQL database 'lms'.**"

---

## Key Functions Used

| Function | Purpose |
|----------|---------|
| `mysqli_connect()` | Connect to MySQL server |
| `mysqli_select_db()` | Select database |
| `mysqli_query()` | Execute SQL query |
| `mysqli_fetch_assoc()` | Fetch results as array |

---

**Ready to present to your teacher!** ✅

