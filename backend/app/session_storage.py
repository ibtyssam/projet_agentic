import json
import os
from pathlib import Path
from typing import Dict, Any

SESSIONS_DIR = Path(__file__).parent.parent / "sessions"
SESSIONS_DIR.mkdir(exist_ok=True)

class SessionStorage:
    """Gère la persistance des sessions en fichiers JSON"""
    
    @staticmethod
    def _get_session_file(thread_id: str) -> Path:
        return SESSIONS_DIR / f"{thread_id}.json"
    
    @staticmethod
    def create_session(thread_id: str) -> Dict[str, Any]:
        """Crée une nouvelle session"""
        session_data = {
            "thread_id": thread_id,
            "messages": [],
            "etape_suivante": "superviseur",
            "num_question": 0,
            "questions": [],
            "reponses": [],
            "plainte_principale": "",
            "antecedents": "",
            "synthese_diagnostic": "",
            "soins_intermediaires": "",
            "traitement_medecin": "",
            "notes_medecin": "",
            "rapport_final": ""
        }
        SessionStorage.save_session(thread_id, session_data)
        return session_data
    
    @staticmethod
    def save_session(thread_id: str, data: Dict[str, Any]) -> None:
        """Sauvegarde une session"""
        session_file = SessionStorage._get_session_file(thread_id)
        with open(session_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    @staticmethod
    def load_session(thread_id: str) -> Dict[str, Any] | None:
        """Charge une session"""
        session_file = SessionStorage._get_session_file(thread_id)
        if not session_file.exists():
            return None
        
        with open(session_file, "r", encoding="utf-8") as f:
            return json.load(f)
    
    @staticmethod
    def list_sessions() -> list:
        """Liste toutes les sessions"""
        sessions = []
        for session_file in SESSIONS_DIR.glob("*.json"):
            try:
                with open(session_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    sessions.append({
                        "thread_id": data.get("thread_id"),
                        "plainte": data.get("plainte_principale"),
                        "etape": data.get("etape_suivante")
                    })
            except:
                pass
        return sessions
    
    @staticmethod
    def delete_session(thread_id: str) -> bool:
        """Supprime une session"""
        session_file = SessionStorage._get_session_file(thread_id)
        if session_file.exists():
            session_file.unlink()
            return True
        return False
