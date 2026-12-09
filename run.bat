@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if not errorlevel 1 (
    py -3 main.py
) else (
    where python >nul 2>&1
    if errorlevel 1 (
        echo Python 3.10 or newer was not found. Install Python and try again.
        echo https://www.python.org/downloads/
        pause
        exit /b 1
    )
    python main.py
)
if errorlevel 1 echo The application exited with an error. Check that Python 3.10 or newer is installed.
pause
