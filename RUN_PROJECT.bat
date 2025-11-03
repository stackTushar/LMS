@echo off
REM LMS Project Runner
REM This batch file helps run the LMS project

setlocal enabledelayedexpansion

echo.
echo ========================================
echo LMS (Library Management System) Runner
echo ========================================
echo.

REM Check if PHP is installed
echo Checking for PHP...
where php >nul 2>&1
if %errorlevel% neq 0 (
    echo WARNING: PHP not found in PATH
    echo.
    echo Please download PHP from: https://www.php.net/downloads
    echo Extract to: C:\php
    echo Then run this script again
    echo.
    pause
    exit /b 1
)

REM Get PHP version
for /f "tokens=*" %%i in ('php -v') do (
    echo Found: %%i
    goto :php_found
)

:php_found
echo.
echo Starting PHP Development Server...
echo.
echo Access the application at:
echo   User Login: http://localhost:8000
echo   Admin Login: http://localhost:8000/admin/index.php
echo.
echo Default Credentials:
echo   Admin Email: admin@gmail.com
echo   Admin Password: admin@1234
echo.
echo Press Ctrl+C to stop the server
echo.

cd /d C:\xampp\htdocs\LMS
php -S localhost:8000

pause

