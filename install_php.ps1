# PHP Installation Helper Script
# This script helps download and install PHP

param(
    [string]$PHPVersion = "8.2.12",
    [string]$InstallPath = "C:\php"
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PHP Installation Helper" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if PHP is already installed
if (Test-Path "$InstallPath\php.exe") {
    Write-Host "✓ PHP is already installed at $InstallPath" -ForegroundColor Green
    & "$InstallPath\php.exe" -v
    exit 0
}

Write-Host "This script will help you install PHP" -ForegroundColor Yellow
Write-Host ""
Write-Host "Option 1: Automatic Download (requires internet)" -ForegroundColor Cyan
Write-Host "Option 2: Manual Download" -ForegroundColor Cyan
Write-Host ""

$choice = Read-Host "Choose option (1 or 2) "

if ($choice -eq "1") {
    Write-Host ""
    Write-Host "Attempting to download PHP $PHPVersion..." -ForegroundColor Yellow
    
    # Try multiple download sources
    $urls = @(
        "https://windows.php.net/downloads/releases/php-$PHPVersion-nts-Win32-vs16-x64.zip",
        "https://www.php.net/distributions/php-$PHPVersion-nts-Win32-vs16-x64.zip"
    )
    
    $downloaded = $false
    $zipFile = "$env:TEMP\php-$PHPVersion.zip"
    
    foreach ($url in $urls) {
        try {
            Write-Host "Trying: $url" -ForegroundColor Gray
            Invoke-WebRequest -Uri $url -OutFile $zipFile -UseBasicParsing -TimeoutSec 30 -ErrorAction Stop
            $downloaded = $true
            Write-Host "✓ Download successful" -ForegroundColor Green
            break
        } catch {
            Write-Host "✗ Download failed from this source" -ForegroundColor Red
        }
    }
    
    if ($downloaded) {
        Write-Host ""
        Write-Host "Extracting PHP..." -ForegroundColor Yellow
        
        # Create install directory
        if (-not (Test-Path $InstallPath)) {
            New-Item -ItemType Directory -Path $InstallPath -Force | Out-Null
        }
        
        # Extract
        Expand-Archive -Path $zipFile -DestinationPath $InstallPath -Force
        
        # Cleanup
        Remove-Item $zipFile -Force
        
        Write-Host "✓ PHP installed successfully at $InstallPath" -ForegroundColor Green
        Write-Host ""
        & "$InstallPath\php.exe" -v
    } else {
        Write-Host ""
        Write-Host "✗ Could not download PHP automatically" -ForegroundColor Red
        Write-Host "Please use Option 2 for manual download" -ForegroundColor Yellow
    }
} elseif ($choice -eq "2") {
    Write-Host ""
    Write-Host "Manual Download Instructions:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Go to: https://www.php.net/downloads" -ForegroundColor White
    Write-Host "2. Click 'Windows builds'" -ForegroundColor White
    Write-Host "3. Download 'VS16 x64 Non Thread Safe' (latest version)" -ForegroundColor White
    Write-Host "4. Extract the ZIP file to: $InstallPath" -ForegroundColor White
    Write-Host "5. Run this script again to verify installation" -ForegroundColor White
    Write-Host ""
    Write-Host "Or extract manually and run:" -ForegroundColor Yellow
    Write-Host "  php -v" -ForegroundColor Gray
    Write-Host ""
} else {
    Write-Host "Invalid choice" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Set up the database using MySQL Workbench" -ForegroundColor White
Write-Host "2. Update PHP connection strings in the project" -ForegroundColor White
Write-Host "3. Run: php -S localhost:8000" -ForegroundColor White
Write-Host ""

