# 🎉 LMS Application - How to Use

## 🟢 Server Status

**STATUS: RUNNING**

- **URL**: http://127.0.0.1:8000
- **Port**: 8000
- **Status**: ✅ Running

---

## 📋 Step-by-Step Guide

### Step 1: Sign Up with New Email

1. Go to http://127.0.0.1:8000
2. Click **"📝 Back to Login"** link at the bottom, then click **"Sign Up"** OR go directly to signup page
3. Fill in the form:
   - **Full Name**: Enter any name (e.g., `John Doe`)
   - **Email**: Enter a NEW email (e.g., `john@gmail.com`)
   - **Password**: Enter a password (e.g., `password123`)
   - **Confirm Password**: Enter the same password
4. Click **"Sign Up"** button
5. ✅ You'll see a success message

### Step 2: Login with Your New Email

1. Go to http://127.0.0.1:8000
2. Enter your credentials:
   - **Email**: `john@gmail.com` (the email you just signed up with)
   - **Password**: `password123` (the password you just created)
3. Click **"Login"** button
4. ✅ You'll be logged in to the dashboard!

### Step 3: Use Dashboard Features

Once logged in, you can:
- ✅ Click **"View Profile"** - See your profile
- ✅ Click **"Edit Profile"** - Edit your information
- ✅ Click **"View Issued Books"** - See books you've issued
- ✅ Click **"Change Password"** - Change your password
- ✅ Click **"Logout"** - Go back to login page

---

## 🔑 Demo Account (Already Registered)

You can also use the demo account:
- **Email**: `admin@gmail.com`
- **Password**: `admin@1234`

---

## 🔐 Admin Login

1. Go to http://127.0.0.1:8000
2. Click **"🔐 Admin Login"** link
3. Enter:
   - **Email**: `admin@gmail.com`
   - **Password**: `admin@1234`
4. Click **"Login"**
5. ✅ You'll see the Admin Dashboard

---

## ✅ What Works

✅ **Sign Up**:
- Create new account with email and password
- Validate passwords match
- Check for duplicate emails
- Store credentials permanently

✅ **Login**:
- Login with any registered email and password
- Access dashboard after login
- Navigate to all pages

✅ **Dashboard**:
- View profile
- Edit profile
- Change password
- View issued books
- Logout

---

## 🎯 Test Scenario

**Try this:**

1. Sign up with: `test@gmail.com` / `test123`
2. You'll see a success message
3. Go back to login page
4. Login with: `test@gmail.com` / `test123`
5. ✅ You'll be logged in!

---

## 📝 Important Notes

- All new accounts are stored in memory (while server is running)
- If you restart the server, only the demo account (`admin@gmail.com`) will be available
- You can create multiple accounts
- Each account needs a unique email

---

**Enjoy your LMS application!** 📚

