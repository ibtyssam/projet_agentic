from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import uuid
from .graph import graphe
from .state import MedicalState
from .session_storage import SessionStorage
from .tools.patient_tools import generer_questions_adaptees

app = FastAPI(title="Système Médical Multi-Agents")

@app.get("/")
async def root():
    """API endpoint de base"""
    return {
        "message": "Système Médical Multi-Agents",
        "version": "1.0",
        "docs": "/docs",
        "openapi": "/openapi.json"
    }

class CasPatient(BaseModel):
    plainte_principale: str
    antecedents: Optional[str] = None

class ResumeConsultation(BaseModel):
    thread_id: str
    etape: str

class ResponseConsultation(BaseModel):
    thread_id: str
    message: str
    etape: str

class ReponsesModel(BaseModel):
    reponses: list

class ValidationMedecinModel(BaseModel):
    physician_notes: str = ""
    physician_treatment: str = ""

class ReponseQuestion(BaseModel):
    thread_id: str
    question_index: int
    reponse: str


@app.post("/sessions/start")
async def demarrer_session():
    """Démarre une nouvelle session de consultation"""
    thread_id = str(uuid.uuid4())
    SessionStorage.create_session(thread_id)
    return {"thread_id": thread_id, "message": "Session créée"}


@app.get("/sessions")
async def lister_sessions():
    """Liste toutes les sessions enregistrées"""
    sessions = SessionStorage.list_sessions()
    return {"sessions": sessions, "count": len(sessions)}


@app.post("/consultation/start")
async def demarrer_consultation(cas: CasPatient, thread_id: str):
    """Démarre une consultation avec un cas patient"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    session["plainte_principale"] = cas.plainte_principale
    session["antecedents"] = cas.antecedents or ""
    session["next"] = "diagnostic_agent"
    session["question_count"] = 0
    session["questions"] = []
    session["reponses"] = []
    
    questions_adaptees = generer_questions_adaptees(cas.plainte_principale)
    session["questions"] = questions_adaptees[:5]  
    SessionStorage.save_session(thread_id, session)
    
    print(f"\n[API] Consultation démarrée - Session: {thread_id}")
    print(f"[API] Plainte: {cas.plainte_principale}")
    print(f"[API] Questions générées: {len(session['questions'])}")
    
    return {
        "thread_id": thread_id, 
        "message": "Consultation démarrée",
        "plainte": cas.plainte_principale,
        "questions": session["questions"],
        "questions_count": len(session["questions"]),
        "next_step": "diagnostic_agent"
    }


@app.post("/consultation/resume")
async def reprendre_consultation(resume: ResumeConsultation):
    """Reprend une consultation interrompue"""
    session = SessionStorage.load_session(resume.thread_id)
    if not session:
        return {"error": "Session not found"}
    
    return {
        "thread_id": resume.thread_id,
        "message": "Consultation reprise",
        "etape": session.get("next"),
        "question_count": session.get("question_count", 0),
        "questions": session.get("questions", []),
        "reponses": session.get("reponses", [])
    }


@app.get("/consultation/{thread_id}/questions")
async def get_questions(thread_id: str):
    """Récupère les questions adaptées à la plainte"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    questions = session.get("questions", [])
    return {
        "thread_id": thread_id,
        "plainte": session.get("plainte_principale"),
        "questions": questions,
        "count": len(questions)
    }


@app.post("/consultation/{thread_id}/responses")
async def enregistrer_reponses(thread_id: str, body: ReponsesModel):
    """Enregistre les réponses aux questions"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    reponses = body.reponses
    session["reponses"] = reponses
    session["question_count"] = len(reponses)
    session["next"] = "physician_review"
    
    SessionStorage.save_session(thread_id, session)
    
    print(f"[API] Réponses enregistrées - Session: {thread_id}")
    print(f"[API] {len(reponses)} réponses reçues")
    
    return {
        "thread_id": thread_id,
        "message": "Réponses enregistrées",
        "count": len(reponses),
        "next_step": "physician_review"
    }


@app.get("/consultation/{thread_id}")
async def get_consultation(thread_id: str):
    """Récupère l'état actuel d'une consultation"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    return {
        "thread_id": thread_id,
        "next": session.get("next"),
        "plainte": session.get("plainte_principale"),
        "antecedents": session.get("antecedents"),
        "questions": session.get("questions", []),
        "question_count": session.get("question_count", 0),
        "reponses": session.get("reponses", []),
        "diagnostic_summary": session.get("diagnostic_summary", ""),
        "interim_care": session.get("interim_care", ""),
        "physician_notes": session.get("physician_notes", ""),
        "physician_treatment": session.get("physician_treatment", ""),
        "final_report": session.get("final_report", "")
    }


@app.post("/consultation/{thread_id}/medecin")
async def validation_medecin(thread_id: str, body: ValidationMedecinModel):
    """Enregistre les notes et traitement du médecin"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    session["physician_notes"] = body.physician_notes
    session["physician_treatment"] = body.physician_treatment
    session["next"] = "report_agent"
    
    SessionStorage.save_session(thread_id, session)
    
    print(f"[API] Validation médecin enregistrée - Session: {thread_id}")
    
    return {
        "thread_id": thread_id,
        "message": "Validation médicale enregistrée",
        "next_step": "report_agent"
    }


@app.get("/consultation/{thread_id}/report")
async def get_rapport(thread_id: str):
    """Génère le rapport final d'une consultation"""
    session = SessionStorage.load_session(thread_id)
    if not session:
        return {"error": "Session not found"}
    
    if not session.get("final_report"):
        from .nodes.report_agent import report_agent
        session = report_agent(session)
        SessionStorage.save_session(thread_id, session)
    
    print(f"[API] Rapport final généré - Session: {thread_id}")
    
    return {
        "thread_id": thread_id,
        "rapport": session.get("final_report", "Rapport non disponible"),
        "next_step": "FINISH"
    }


@app.get("/health")
async def health():
    """Vérification de santé de l'API"""
    return {"status": "OK"}
