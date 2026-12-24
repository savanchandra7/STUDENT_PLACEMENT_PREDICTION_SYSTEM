@echo off
title Student Placement Prediction System

cd /d "%~dp0Student_Placement_Prediction"

if not exist "venv\Scripts\python.exe" (
    echo Virtual environment not found!
    pause
    exit /b 1
)

start "" cmd /c "timeout /t 5 /nobreak >nul & start msedge --app=http://localhost:8501"

"venv\Scripts\python.exe" -m streamlit run app.py

pause
