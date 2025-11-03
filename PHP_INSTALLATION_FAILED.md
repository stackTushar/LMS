# ⚠️ PHP Installation - Network Issue

## Problem
Automatic PHP download from the internet is not working reliably on this system. The network connection is available, but the PHP download is timing out or failing.

## Solutions

### Solution 1: Manual Download (Recommended)

Since automatic download isn't working, please download PHP manually:

1. **Open your browser**
2. **Go to**: https://windows.php.net/downloads/releases/
3. **Download one of these files**:
   - `php-8.2.12-nts-Win32-vs16-x64.zip` (Latest, Recommended)
   - `php-8.1.26-nts-Win32-vs16-x64.zip` (Stable)
   - `php-7.4.33-nts-Win32-vs16-x64.zip` (Older but stable)

4. **Extract the ZIP file**:
   - Right-click the downloaded ZIP
   - Select "Extract All..."
   - Extract to: **`C:\php`**

5. **Verify installation**:
   ```powershell
   php -v
   ```

### Solution 2: Use XAMPP's PHP (If Available)

If XAMPP has PHP installed:
```powershell
# Check if XAMPP PHP exists
Get-ChildItem "C:\xampp\php" -Filter "php.exe"

# If found, add to PATH or use full path
C:\xampp\php\php.exe -v
```

### Solution 3: Use Portable PHP

Download a portable PHP from:
- https://www.apachefriends.org/ (XAMPP - includes PHP)
- https://www.wampserver.com/ (WampServer - includes PHP)
- https://www.laragon.org/ (Laragon - includes PHP)

### Solution 4: Use WSL (Windows Subsystem for Linux)

If you have WSL installed:
```bash
wsl
sudo apt-get update
sudo apt-get install php
php -v
```

---

## After Installing PHP

Once PHP is installed, verify it works:

```powershell
# Test PHP
php -v

# Test PHP with a simple script
php -r "echo 'PHP is working!'; echo PHP_VERSION;"

# Navigate to project
cd C:\xampp\htdocs\LMS

# Start development server
php -S localhost:8000
```

---

## Troubleshooting

### Issue: "php: The term 'php' is not recognized"

**Solution**: Add PHP to system PATH

1. Open Start menu
2. Search for "Environment Variables"
3. Click "Edit the system environment variables"
4. Click "Environment Variables" button
5. Under "System variables", find "Path"
6. Click "Edit"
7. Click "New"
8. Type: `C:\php`
9. Click OK on all dialogs
10. **Restart PowerShell**
11. Try `php -v` again

### Issue: Still can't download PHP

Try these alternatives:
- Use a different browser (Chrome, Firefox, Edge)
- Try downloading from: https://www.php.net/distributions/
- Use a VPN if your network blocks downloads
- Download on a different computer and transfer via USB

---

## Next Steps

1. **Download PHP manually** using Solution 1
2. **Extract to C:\php**
3. **Verify with**: `php -v`
4. **Then proceed to**: STEP 2: Set Up Database

---

## Files Ready for Next Steps

Once PHP is installed, these files are ready:
- `STEP_2_DATABASE_SETUP.md` - Database setup guide
- `setup_database.sql` - SQL schema file
- `lms.sql` - Complete database schema

---

## Support

If you need help:
1. Check that `C:\php\php.exe` exists
2. Verify file size is > 50 MB
3. Try using full path: `C:\php\php.exe -v`
4. Restart your computer if PATH changes don't work

