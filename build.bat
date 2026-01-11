@echo off
REM Build Script for Student Data Management Application
REM Sanjay Bhokare Group of Institutes, Miraj

echo ============================================================
echo Student Data Management Application - Build Script
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo [1/4] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/4] Installing PyInstaller...
pip install pyinstaller
if errorlevel 1 (
    echo ERROR: Failed to install PyInstaller
    pause
    exit /b 1
)

echo.
echo [3/4] Building standalone executable...
pyinstaller build.spec
if errorlevel 1 (
    echo ERROR: Build failed
    pause
    exit /b 1
)

echo.
echo [4/4] Build completed successfully!
echo.
echo ============================================================
echo The executable has been created in the 'dist' folder
echo Executable name: SBGI_Student_Management.exe
echo ============================================================
echo.
echo You can now distribute the executable to the college.
echo.

pause
