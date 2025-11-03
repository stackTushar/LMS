# STEP 1: INSTALL PHP - Detailed Guide

## What is PHP?
PHP is a server-side programming language that processes the LMS application code and communicates with the database.

## Installation Steps

### Method 1: Manual Download (Recommended)

#### Step 1.1: Open Web Browser
1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to: **https://www.php.net/downloads**

#### Step 1.2: Download PHP
1. Look for "Windows builds" section
2. Find the latest version (e.g., PHP 8.2.x or higher)
3. Click on **"VS16 x64 Non Thread Safe"** link
4. This will download a ZIP file (about 50-60 MB)
5. Wait for download to complete

#### Step 1.3: Extract PHP
1. Open File Explorer
2. Go to your Downloads folder
3. Find the PHP ZIP file (e.g., `php-8.2.12-nts-Win32-vs16-x64.zip`)
4. Right-click on it
5. Select **"Extract All..."**
6. Choose destination: **`C:\php`**
7. Click "Extract"
8. Wait for extraction to complete (1-2 minutes)

#### Step 1.4: Verify Installation
1. Open PowerShell (search for "PowerShell" in Start menu)
2. Type this command:
   ```powershell
   php -v
   ```
3. Press Enter
4. You should see PHP version information like:
   ```
   PHP 8.2.12 (cli) (built: Oct 17 2023 15:47:14) (NTS Visual C++ 2019 x64)
   ```

### Method 2: Using PowerShell Script

If you prefer automated installation:

```powershell
cd C:\xampp\htdocs\LMS
.\install_php_simple.ps1
```

---

## Troubleshooting

### Issue: "php: The term 'php' is not recognized"

**Solution 1: Add PHP to PATH**
1. Open Start menu
2. Search for "Environment Variables"
3. Click "Edit the system environment variables"
4. Click "Environment Variables" button
5. Under "System variables", find "Path"
6. Click "Edit"
7. Click "New"
8. Type: `C:\php`
9. Click OK on all dialogs
10. Restart PowerShell
11. Try `php -v` again

**Solution 2: Use Full Path**
```powershell
C:\php\php.exe -v
```

### Issue: Download Failed

**Solution:**
1. Try downloading from alternative source: https://windows.php.net/downloads/releases/
2. Or download from: https://www.php.net/distributions/
3. Make sure you have internet connection
4. Try a different browser

### Issue: Extraction Failed

**Solution:**
1. Make sure `C:\php` folder exists (create it if needed)
2. Try extracting with 7-Zip or WinRAR instead of Windows built-in
3. Download PHP again if file is corrupted

---

## Verification Checklist

After installation, verify:

- [ ] PHP ZIP file downloaded successfully
- [ ] Extracted to `C:\php` folder
- [ ] `C:\php\php.exe` file exists
- [ ] `php -v` command shows version information
- [ ] PHP version is 7.2 or higher (8.0+ recommended)

---

## Next Step

Once PHP is installed and verified, proceed to:
**STEP 2: Set Up Database**

---

## Quick Reference

| Item | Value |
|------|-------|
| Download URL | https://www.php.net/downloads |
| Extract to | `C:\php` |
| Verify command | `php -v` |
| Minimum version | PHP 7.2 |
| Recommended version | PHP 8.0+ |

---

## Need Help?

If you get stuck:
1. Check that `C:\php` folder exists
2. Check that `php.exe` is in `C:\php`
3. Try using full path: `C:\php\php.exe -v`
4. Restart PowerShell after adding to PATH
5. Try a different browser if download fails

