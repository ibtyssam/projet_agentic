"""
API FastAPI - Démarrage du serveur backend
Lancer: python main.py ou uvicorn backend.app.api:app --reload
"""

import sys
sys.path.insert(0, 'backend')

from app.api import app

if __name__ == "__main__":
    import uvicorn
    print("\n[API] Démarrage sur http://localhost:8000")
    print("[DOCS] http://localhost:8000/docs\n")
    uvicorn.run("backend.app.api:app", host="0.0.0.0", port=8000, reload=True)
