@echo off
REM Todo App Launcher Script for Windows
REM This script helps you run the Todo App with proper environment setup

echo ===================================================
echo     Todo App - FastAPI + Neon Database
echo ===================================================
echo.

REM Check if UV is installed
where uv >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] UV is not installed or not in PATH
    echo.
    echo To install UV, run one of the following:
    echo   1. winget install astral-sh.uv
    echo   2. pip install uv
    echo   3. Visit https://astral.sh/uv/
    echo.
    pause
    exit /b 1
)

echo [✓] UV found

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed
    echo.
    echo Please install Python 3.9+ from https://www.python.org/
    echo.
    pause
    exit /b 1
)

echo [✓] Python found
echo.

REM Sync dependencies
echo [*] Syncing dependencies...
uv sync

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] Failed to sync dependencies
    echo.
    pause
    exit /b 1
)

echo [✓] Dependencies synced
echo.

REM Test setup (optional)
echo [*] Testing database setup...
uv run python test_setup.py

echo.
echo ===================================================
echo     Starting Todo App Server
echo ===================================================
echo.
echo Server will start on: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press CTRL+C to stop the server
echo.

REM Run the application
uv run python main.py

pause
