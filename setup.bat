@echo off
REM Setup script for AutoGen Research Institute (Windows)

echo ========================================================================
echo    AutoGen Research Institute - Windows Setup
echo ========================================================================
echo.

REM Step 1: Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)
python --version
echo.

REM Step 2: Create virtual environment
echo [2/5] Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Step 3: Activate and install dependencies
echo [3/5] Installing dependencies...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.

REM Step 4: Create .env if needed
echo [4/5] Checking environment configuration...
if not exist ".env" (
    copy .env.example .env
    echo Created .env file from template
)
echo.

REM Step 5: Prompt for API key
echo [5/5] OpenAI API Key Configuration
echo.
echo Please enter your OpenAI API key (starts with sk-):
set /p API_KEY="API Key: "

if not "%API_KEY%"=="" (
    echo OPENAI_API_KEY=%API_KEY%> .env
    echo ✓ API key saved to .env
) else (
    echo ⚠ No API key entered. You'll need to edit .env manually.
)
echo.

REM Create output directories
if not exist "output" mkdir output
if not exist "workspace" mkdir workspace

echo ========================================================================
echo ✅ SETUP COMPLETE!
echo ========================================================================
echo.
echo Next steps:
echo 1. Activate the virtual environment:
echo    venv\Scripts\activate
echo.
echo 2. Run your first research paper:
echo    python main.py "Your research idea here"
echo.
echo For more information, see QUICKSTART.md
echo.
pause
