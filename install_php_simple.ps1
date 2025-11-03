# Simple PHP Installation Script

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "PHP Installation Helper" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$PHPPath = "C:\php"
$PHPExe = "$PHPPath\php.exe"

# Check if PHP is already installed
if (Test-Path $PHPExe) {
    Write-Host "PHP is already installed at $PHPPath" -ForegroundColor Green
    & $PHPExe -v
    exit 0
}

Write-Host "PHP is not installed." -ForegroundColor Yellow
Write-Host ""
Write-Host "Please download PHP manually:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Go to: https://www.php.net/downloads" -ForegroundColor White
Write-Host "2. Click 'Windows builds'" -ForegroundColor White
Write-Host "3. Download 'VS16 x64 Non Thread Safe' (latest version)" -ForegroundColor White
Write-Host "4. Extract the ZIP file to: $PHPPath" -ForegroundColor White
Write-Host ""
Write-Host "After extraction, verify with:" -ForegroundColor Yellow
Write-Host "  php -v" -ForegroundColor Gray
Write-Host ""

