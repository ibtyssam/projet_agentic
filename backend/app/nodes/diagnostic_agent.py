from ..state import MedicalState
from ..tools.patient_tools import poser_question, generer_questions_adaptees
from ..tools.care_tools import generer_synthese, recommandations_interim
from ..tools.mcp_client import mcp


def diagnostic_agent(etat: MedicalState) -> MedicalState:
    plainte = etat.get("plainte_principale", "Problème médical")
    
    if "questions" not in etat:
        etat["questions"] = []
    if "reponses" not in etat:
        etat["reponses"] = []
    if "question_count" not in etat:
        etat["question_count"] = 0
    
    reference_result = mcp.get_reference(plainte)
    questions_adaptees = generer_questions_adaptees(plainte)
    
    for i, q in enumerate(questions_adaptees[:5], 1):
        etat["questions"].append(q)
        reponse = poser_question(q)
        etat["reponses"].append(reponse)
        etat["question_count"] = i
    
    symptoms_text = " ".join(etat["reponses"])
    symptom_analysis = mcp.check_symptoms([symptoms_text])
    red_flags_result = mcp.detect_red_flags(symptoms_text)
    
    qa_str = "\n".join([f"Q{i+1}: {q}\nR{i+1}: {r}" for i, (q, r) in enumerate(zip(etat["questions"], etat["reponses"]))])
    
    enhanced_qa = f"""
ENTRETIEN PATIENT:
{qa_str}

ANALYSE MCP:
- Références médicales: {reference_result.get('reference', 'N/A')}
- Analyse symptômes: {symptom_analysis.get('analysis', 'N/A')}
- Red flags: {red_flags_result.get('red_flags', 'N/A')}
"""
    
    etat["diagnostic_summary"] = generer_synthese(enhanced_qa)
    etat["interim_care"] = recommandations_interim(plainte)
    etat["next"] = "physician_review"
    
    return etat
