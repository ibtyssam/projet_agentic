"""
Client API FastAPI pour Streamlit
"""

import requests
from typing import Optional, Dict, Any

API_URL = "http://localhost:8000"


class APIClient:
    def __init__(self, base_url: str = API_URL):
        self.base_url = base_url
    
    def create_session(self) -> Optional[str]:
        """Crée une nouvelle session"""
        try:
            response = requests.post(f"{self.base_url}/sessions/start")
            if response.status_code == 200:
                return response.json().get("thread_id")
        except Exception as e:
            print(f"Erreur création session: {e}")
        return None
    
    def start_consultation(self, thread_id: str, plainte_principale: str, antecedents: str = "") -> Dict[str, Any]:
        """Démarre une consultation"""
        try:
            response = requests.post(
                f"{self.base_url}/consultation/start",
                params={"thread_id": thread_id},
                json={
                    "plainte_principale": plainte_principale,
                    "antecedents": antecedents or ""
                }
            )
            if response.status_code == 200:
                return response.json()
            return {"error": f"Erreur {response.status_code}", "details": response.text}
        except Exception as e:
            print(f"Erreur démarrage consultation: {e}")
            return {"error": str(e)}
    
    def get_consultation_state(self, thread_id: str) -> Optional[Dict[str, Any]]:
        """Récupère l'état actuel de la consultation"""
        try:
            response = requests.get(f"{self.base_url}/consultation/{thread_id}")
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"Erreur récupération état: {e}")
        return None
    
    def get_consultation_questions(self, thread_id: str) -> Optional[Dict[str, Any]]:
        """Récupère les questions adaptées"""
        try:
            response = requests.get(f"{self.base_url}/consultation/{thread_id}/questions")
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"Erreur récupération questions: {e}")
        return {"error": str(e)}
    
    def enregistrer_reponses(self, thread_id: str, reponses: list) -> Dict[str, Any]:
        """Enregistre les réponses aux questions"""
        try:
            response = requests.post(
                f"{self.base_url}/consultation/{thread_id}/responses",
                json={"reponses": reponses}
            )
            if response.status_code == 200:
                return response.json()
            return {"error": f"Erreur {response.status_code}", "details": response.text}
        except Exception as e:
            print(f"Erreur enregistrement réponses: {e}")
            return {"error": str(e)}
    
    def enregistrer_validation_medecin(self, thread_id: str, notes: str = "", traitement: str = "") -> Dict[str, Any]:
        """Enregistre les notes et traitement du médecin"""
        try:
            response = requests.post(
                f"{self.base_url}/consultation/{thread_id}/medecin",
                json={
                    "notes_medecin": notes,
                    "traitement_medecin": traitement
                }
            )
            if response.status_code == 200:
                return response.json()
            return {"error": f"Erreur {response.status_code}", "details": response.text}
        except Exception as e:
            print(f"Erreur validation médecin: {e}")
            return {"error": str(e)}
    
    def resume_consultation(self, thread_id: str, etape: str) -> bool:
        """Reprend une consultation interrompue"""
        try:
            response = requests.post(
                f"{self.base_url}/consultation/resume",
                json={"thread_id": thread_id, "etape": etape}
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Erreur reprise consultation: {e}")
        return False
    
    def get_rapport(self, thread_id: str) -> Optional[str]:
        """Récupère le rapport final"""
        try:
            response = requests.get(f"{self.base_url}/consultation/{thread_id}/report")
            if response.status_code == 200:
                return response.json().get("rapport")
        except Exception as e:
            print(f"Erreur récupération rapport: {e}")
        return None
    
    def health_check(self) -> bool:
        """Vérifie la santé de l'API"""
        try:
            response = requests.get(f"{self.base_url}/health")
            return response.status_code == 200
        except:
            return False
    
    def list_sessions(self) -> Dict[str, Any]:
        """Liste toutes les sessions enregistrées"""
        try:
            response = requests.get(f"{self.base_url}/sessions")
            if response.status_code == 200:
                return response.json()
            return {"error": f"Erreur {response.status_code}", "sessions": [], "count": 0}
        except Exception as e:
            print(f"Erreur récupération sessions: {e}")
            return {"error": str(e), "sessions": [], "count": 0}


# Instance globale
api_client = APIClient()
