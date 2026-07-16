@echo off
echo.
echo 🚀 PDF to Excel Extractor - Local Setup
echo ========================================
echo.

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH.
    echo Please install Python 3.10+ from python.org
    pause
    exit /b 1
)

echo ✓ Python found:
python --version

REM Create virtual environment
echo.
echo 📦 Setting up Python virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo 🔧 Creating .env file...
    copy .env.example .env
)

echo.
echo ✓ Setup complete!
echo.
echo To start the services:
echo.
echo Option 1: Using Docker Compose (requires Docker Desktop)
echo   docker-compose up
echo.
echo Option 2: Manual setup
echo   Terminal 1 - Backend:
echo     venv\Scripts\activate.bat
echo     python app.py
echo.
echo   Terminal 2 - Frontend:
echo     python -m http.server 8000
echo.
echo Then open http://localhost:8000 in your browser
echo.
pause
