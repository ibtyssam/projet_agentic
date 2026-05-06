@echo off
REM Démarrage du système médical multi-agents

title Système Médical Multi-Agents

echo.
echo ========================================
echo Système Médical Multi-Agents
echo ========================================
echo.

REM Backend
echo Démarrage du serveur API...
cd backend
start "Backend API" cmd /k uvicorn app.api:app --reload --port 8000

REM Attendre un peu
timeout /t 3 /nobreak

REM Frontend
echo Démarrage de l'interface...
cd ..\frontend
start "Frontend Streamlit" cmd /k streamlit run app.py

cd ..

echo.
echo ========================================
echo Services en cours de démarrage:
echo - Backend API: http://localhost:8000
echo - Frontend UI: http://localhost:8501
echo - API Docs:    http://localhost:8000/docs
echo ========================================
echo.
pause
