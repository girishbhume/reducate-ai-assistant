@echo off
REM Runs all 25 test questions and writes the score sheets into evaluation\
cd /d "%~dp0"
python measure.py
pause
