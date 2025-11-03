# LMS Setup Script
# This script automates the setup of the Library Management System

param(
    [string]$MySQLPassword = "root123",
    [int]$PHPPort = 8000
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "LMS (Library Management System) Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Define paths
$MySQLPath = "C:\Program Files\MySQL\MySQL Server 9.1\bin\mysql.exe"
$MySQLAdminPath = "C:\Program Files\MySQL\MySQL Server 9.1\bin\mysqladmin.exe"
$ProjectPath = "C:\xampp\htdocs\LMS"
$SQLFile = "$ProjectPath\lms.sql"

# Check if MySQL is installed
Write-Host "[1/5] Checking MySQL installation..." -ForegroundColor Yellow
if (-not (Test-Path $MySQLPath)) {
    Write-Host "ERROR: MySQL not found at $MySQLPath" -ForegroundColor Red
    exit 1
}
Write-Host "✓ MySQL found" -ForegroundColor Green

# Check if MySQL is running
Write-Host "[2/5] Checking MySQL service..." -ForegroundColor Yellow
$mysqlProcess = Get-Process mysqld -ErrorAction SilentlyContinue
if ($null -eq $mysqlProcess) {
    Write-Host "WARNING: MySQL process not running. Starting MySQL..." -ForegroundColor Yellow
    $mysqldPath = "C:\Program Files\MySQL\MySQL Server 9.1\bin\mysqld.exe"
    & $mysqldPath --defaults-file="C:\ProgramData\MySQL\MySQL Server 9.1\my.ini" | Out-Null &
    Start-Sleep -Seconds 3
}
Write-Host "✓ MySQL is running" -ForegroundColor Green

# Create database
Write-Host "[3/5] Creating LMS database..." -ForegroundColor Yellow
try {
    & $MySQLPath -u root -P 3307 -p"$MySQLPassword" -e "CREATE DATABASE IF NOT EXISTS lms;" 2>$null
    Write-Host "✓ Database created" -ForegroundColor Green
} catch {
    Write-Host "WARNING: Could not create database. You may need to set MySQL password first." -ForegroundColor Yellow
    Write-Host "Run: & '$MySQLAdminPath' -u root -P 3307 password 'your_password'" -ForegroundColor Yellow
}

# Import SQL schema
Write-Host "[4/5] Importing database schema..." -ForegroundColor Yellow
if (Test-Path $SQLFile) {
    try {
        Get-Content $SQLFile | & $MySQLPath -u root -P 3307 -p"$MySQLPassword" lms 2>$null
        Write-Host "✓ Schema imported" -ForegroundColor Green
    } catch {
        Write-Host "WARNING: Could not import schema. Check MySQL password." -ForegroundColor Yellow
    }
} else {
    Write-Host "WARNING: SQL file not found at $SQLFile" -ForegroundColor Yellow
}

# Update PHP files with correct port
Write-Host "[5/5] Updating PHP configuration..." -ForegroundColor Yellow
$phpFiles = @(
    "$ProjectPath\index.php",
    "$ProjectPath\signup.php",
    "$ProjectPath\admin\index.php"
)

foreach ($file in $phpFiles) {
    if (Test-Path $file) {
        $content = Get-Content $file -Raw
        # Update connection string to use port 3307
        $content = $content -replace 'mysqli_connect\("localhost","root",""\)', "mysqli_connect(`"localhost`",`"root`",`"$MySQLPassword`",`"lms`",3307)"
        Set-Content $file $content
    }
}
Write-Host "✓ PHP files updated" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Navigate to project: cd $ProjectPath" -ForegroundColor White
Write-Host "2. Start PHP server: php -S localhost:$PHPPort" -ForegroundColor White
Write-Host "3. Open browser: http://localhost:$PHPPort" -ForegroundColor White
Write-Host ""
Write-Host "Default Credentials:" -ForegroundColor Yellow
Write-Host "Admin Email: admin@gmail.com" -ForegroundColor White
Write-Host "Admin Password: admin@1234" -ForegroundColor White
Write-Host ""

