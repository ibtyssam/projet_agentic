#!/bin/bash

echo ""
echo "========================================"
echo "Système Médical Multi-Agents"
echo "========================================"
echo ""

# Backend
echo "Démarrage du serveur API..."
cd backend
uvicorn app.api:app --reload --port 8000 &
BACKEND_PID=$!

sleep 3

# Frontend
echo "Démarrage de l'interface..."
cd ../frontend
streamlit run app.py &
FRONTEND_PID=$!

cd ..

echo ""
echo "========================================"
echo "Services en cours de démarrage:"
echo "- Backend API: http://localhost:8000"
echo "- Frontend UI: http://localhost:8501"
echo "- API Docs:    http://localhost:8000/docs"
echo "========================================"
echo ""

# Gestion de l'arrêt
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" SIGINT SIGTERM
wait
