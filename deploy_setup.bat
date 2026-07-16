@echo off
setlocal enabledelayedexpansion
echo.
echo ========================================================
echo 🚀 PDF to Excel Extractor - Hosting Deployment Assistant
echo ========================================================
echo.
echo This script will help you initialize Git and push your files to GitHub,
echo which is needed to host your app on Render (Backend) and Netlify (Frontend).
echo.

REM Verify we are in the correct directory
if not exist app.py (
    echo ❌ Error: This script must be run from inside the web-ui directory!
    pause
    exit /b 1
)

REM Check if git is installed
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Error: Git is not installed or not in your system PATH.
    echo Please install Git from https://git-scm.com/ and try again.
    pause
    exit /b 1
)

REM Step 1: Initialize Git if not already done
if not exist .git (
    echo 📦 Step 1: Initializing a new Git repository...
    git init -b main
    if %errorlevel% neq 0 (
        echo ❌ Failed to initialize Git repository.
        pause
        exit /b 1
    )
) else (
    echo ✓ Git repository already initialized.
)

REM Step 2: Add and Commit Files
echo.
echo 📝 Step 2: Staging and committing files...
git add .
git commit -m "Configure API URL settings and cross-platform tempfile support" >nul 2>nul
echo ✓ Files staged and committed.

REM Step 3: Link to GitHub Remote
echo.
echo 🌐 Step 3: Link to GitHub
echo.
echo Please do the following:
echo   1. Go to https://github.com/new
echo   2. Create a new repository named: pdf-to-excel-extractor
echo   3. Leave it empty (do NOT check "Add a README", "Add .gitignore", or "Choose a license")
echo   4. Copy the repository URL (it looks like: https://github.com/your-username/pdf-to-excel-extractor.git)
echo.
set /p github_url="Paste your GitHub repository URL here and press Enter: "

if "%github_url%"=="" (
    echo.
    echo ⚠️ No URL provided. Git repository is committed locally but not pushed.
    goto instructions
)

REM Remove existing origin if it exists
git remote remove origin >nul 2>nul

REM Add new origin
git remote add origin %github_url%
if %errorlevel% neq 0 (
    echo ❌ Failed to add remote origin. Please check the URL and try again.
    pause
    exit /b 1
)

echo.
echo 📤 Step 4: Pushing code to GitHub...
git branch -M main
git push -u origin main

if %errorlevel% neq 0 (
    echo.
    echo ❌ Push failed! This is usually because you are not authenticated with Git/GitHub.
    echo Please authenticate or run:
    echo   git push -u origin main
    echo manually in a terminal after logging in.
    echo.
) else (
    echo.
    echo 🎉 Successfully pushed code to GitHub!
)

:instructions
echo.
echo ========================================================
echo ☁️ Deployment Instructions
echo ========================================================
echo.
echo 1️⃣ DEPLOY BACKEND (Render)
echo ----------------------------------------------------
echo   a. Go to https://dashboard.render.com
echo   b. Click "New +" and select "Web Service"
echo   c. Connect your GitHub repository "pdf-to-excel-extractor"
echo   d. Configure the service settings:
echo      - Name: pdf-extractor-api
echo      - Environment/Runtime: Python 3
echo      - Build Command: pip install -r requirements.txt
echo      - Start Command: gunicorn app:app
echo      - Plan: Free
echo   e. Click "Deploy Web Service"
echo   f. Wait for deployment to complete and copy the Web Service URL
echo      (e.g., https://pdf-extractor-api-xxxx.onrender.com)
echo.
echo 2️⃣ DEPLOY FRONTEND (Netlify)
echo ----------------------------------------------------
echo   a. Go to https://app.netlify.com
echo   b. Click "Add new site" -> "Import from Git"
echo   c. Connect your GitHub account and select "pdf-to-excel-extractor"
echo   d. Configure the build settings:
echo      - Build command: (leave empty or use: echo 'Static Site')
echo      - Publish directory: . (dot)
echo   e. Click "Deploy site"
echo   f. Open your Netlify site URL in your browser!
echo.
echo 3️⃣ CONNECT FRONTEND TO BACKEND
echo ----------------------------------------------------
echo   a. On your deployed Netlify frontend, click the Gear icon (⚙️) at the top-right.
echo   b. Paste your Render backend URL (from step 1f) into the input box.
echo   c. Click "Save". The status badge should show "Online" or "Healthy".
echo   d. Start extracting marksheets!
echo.
echo ========================================================
pause
