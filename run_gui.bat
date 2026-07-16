@echo off
title PDF to Excel Extractor - Local GUI Launcher
echo.
echo ========================================================
echo 🚀 Starting PDF to Excel Extractor GUI...
echo ========================================================
echo.

REM Verify Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Error: Python is not installed or not in your system PATH.
    echo Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

REM Verify we have venv set up, otherwise run setup.bat
if not exist venv (
    echo 📦 Virtual environment not found. Initializing setup...
    call setup.bat
)

REM Start the backend API server in a minimized window
echo 🔌 Starting Backend API Server (port 5000)...
start "PDF Extractor Backend" /min cmd /c "call venv\Scripts\activate.bat && python app.py"

REM Wait a couple of seconds for backend to start
timeout /t 2 /nobreak >nul

REM Open index.html in default browser
echo 🌐 Opening Frontend User Interface...
start index.html

echo.
echo ========================================================
echo 🎉 GUI is now running!
echo ========================================================
echo.
echo 📝 Note: Keep the minimized "PDF Extractor Backend" command
echo    window open while using the application.
echo.
timeout /t 5
