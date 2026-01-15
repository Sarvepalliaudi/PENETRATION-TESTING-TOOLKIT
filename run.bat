@echo off
REM Penetration Testing Toolkit - Web Version Launcher

echo.
echo ========================================
echo  Penetration Testing Toolkit
echo  Web Application Launcher
echo ========================================
echo.

REM Check if Flask is installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo Installing Flask...
    pip install Flask==2.3.0 Werkzeug==2.3.0
)

echo.
echo Starting web application...
echo Opening http://localhost:5000 in your browser
echo.
echo Press Ctrl+C to stop the server
echo.

python app.py
