@echo off
REM One time setup on Windows. Run this once, then use run_app.bat
cd /d "%~dp0"
echo Installing the one Python package this project needs...
python -m pip install -r requirements.txt
echo.
echo Checking that Ollama is installed...
where ollama >nul 2>nul
if errorlevel 1 (
  echo Ollama is not installed. Download it from https://ollama.com/download and run this file again.
  pause
  exit /b
)
echo Pulling the model, about 2 GB, one time...
ollama pull llama3.2:3b
echo.
echo Done. Now double click run_app.bat
pause
