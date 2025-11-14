@echo off
echo Building Time Widget executable...
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
)

REM Run the build script
python build_exe.py

echo.
echo Done! Check the 'dist' folder for TimeWidget.exe
pause

