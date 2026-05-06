from ..state import MedicalState
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from ..tools.mcp_client import mcp

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0.7)


def report_agent(etat: MedicalState) -> MedicalState:
    qa_str = "\n".join([f"Q{i}: {q} - R{i}: {r}" for i, (q, r) in enumerate(zip(etat.get("questions", []), etat.get("reponses", [])), 1)])
    
    medications_mentioned = []
    for response in etat.get("reponses", []):
        if any(med in response.lower() for med in ["médicament", "médicaments", "traitement", "pharmacie", "pilule"]):
            medications_mentioned.append(response)
    
    medication_analysis = "Non applicable"
    if medications_mentioned:
        medication_analysis = mcp.check_interactions(medications_mentioned)
    
    prompt = f"""Générer un rapport médical final structuré et professionnel.

DONNEES DU CAS:
- Plainte principale: {etat.get('plainte_principale', 'N/A')}
- Antécédents: {etat.get('antecedents', 'N/A')}
- Entretien patient: {qa_str}
- Synthèse diagnostic: {etat.get('diagnostic_summary', 'N/A')}
- Soins intermédiaires: {etat.get('interim_care', 'N/A')}
- Observations médecin: {etat.get('physician_notes', 'N/A')}
- Traitement/Conduite: {etat.get('physician_treatment', 'N/A')}
- Analyse médicaments MCP: {medication_analysis}

FORMAT du rapport:
1. RÉSUMÉ DU CAS
   - Identification patient
   - Motif de consultation
   - Contexte général

2. PLAINTES PRINCIPALES
   - Description détaillée
   - Durée et évolution
   - Facteurs déclenchants

3. ANAMNÈSE DÉTAILLÉE
   - Questions cliniques posées
   - Réponses du patient
   - Antécédents pertinents

4. ÉVALUATION CLINIQUE
   - Synthèse diagnostique
   - Analyse des symptômes
   - Signes d'alerte identifiés

5. PLAN THÉRAPEUTIQUE
   - Traitement proposé
   - Recommandations
   - Suivi prévu

6. CONCLUSION
   - Résumé et pronostic
   - Points de vigilance

Générer un rapport complet, structuré et professionnel."""

    etat["final_report"] = llm.invoke(prompt).content
    return etat
