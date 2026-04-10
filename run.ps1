# Todo App Launcher Script for PowerShell
# This script helps you run the Todo App with proper environment setup

Write-Host "===================================================" -ForegroundColor Cyan
Write-Host "     Todo App - FastAPI + Neon Database" -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host ""

# Check if UV is installed
try {
    $uvVersion = uv --version
    Write-Host "[✓] UV found: $uvVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] UV is not installed or not in PATH" -ForegroundColor Red
    Write-Host ""
    Write-Host "To install UV, run one of the following:" -ForegroundColor Yellow
    Write-Host "  1. winget install astral-sh.uv" -ForegroundColor White
    Write-Host "  2. pip install uv" -ForegroundColor White
    Write-Host "  3. Visit https://astral.sh/uv/" -ForegroundColor White
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if Python is installed
try {
    $pythonVersion = python --version
    Write-Host "[✓] Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python is not installed" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python 3.9+ from https://www.python.org/" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Sync dependencies
Write-Host "[*] Syncing dependencies..." -ForegroundColor Yellow
uv sync

if ($LASTEXITCODE -ne 0) {
    Write-Host "[ERROR] Failed to sync dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "[✓] Dependencies synced" -ForegroundColor Green
Write-Host ""

# Test setup (optional)
Write-Host "[*] Testing database setup..." -ForegroundColor Yellow
uv run python test_setup.py

Write-Host ""
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host "     Starting Todo App Server" -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Server will start on: http://localhost:8000" -ForegroundColor Green
Write-Host "API Documentation: http://localhost:8000/docs" -ForegroundColor Green
Write-Host ""
Write-Host "Press CTRL+C to stop the server" -ForegroundColor Yellow
Write-Host ""

# Run the application
uv run python main.py
