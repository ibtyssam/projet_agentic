
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0.3)


class MCPClient:
    def __init__(self):
        self.tools = {}
    
    def register_tool(self, name: str, tool_func):
        self.tools[name] = tool_func
    
    def get_medical_tools(self):
        return {
            "symptom_checker": self.check_symptoms,
            "drug_interaction": self.check_interactions,
            "medical_reference": self.get_reference,
            "red_flag_detector": self.detect_red_flags
        }
    
    @tool
    def check_symptoms(symptoms: list) -> dict:
        """Check symptoms and provide medical assessment."""
        prompt = f"""Analysez les symptômes suivants et fournissez une évaluation médicale prudente:

Symptômes: {', '.join(symptoms)}

Retournez un JSON avec:
- severity: low/medium/high
- urgency: consultation/emergency/monitoring  
- possible_causes: liste de 3-5 possibilités maximum
- red_flags: liste des signes d'alerte identifiés"""
        
        try:
            response = llm.invoke(prompt)
            return {"status": "analyzed", "analysis": response.content, "symptoms": symptoms}
        except Exception as e:
            return {"status": "error", "error": str(e), "symptoms": symptoms}
    
    @tool
    def check_interactions(medications: list) -> dict:
        """Check potential drug interactions."""
        prompt = f"""Analysez les interactions potentielles entre ces médicaments:

Médicaments: {', '.join(medications)}

Retournez un JSON avec:
- interaction_risk: low/medium/high
- contraindications: liste des contre-indications
- recommendations: recommandations de prudence
- monitoring_needed: surveillance requise"""
        
        try:
            response = llm.invoke(prompt)
            return {"status": "analyzed", "analysis": response.content, "medications": medications}
        except Exception as e:
            return {"status": "error", "error": str(e), "medications": medications}
    
    @tool
    def get_reference(condition: str) -> dict:
        """Get medical reference information for a condition."""
        prompt = f"""Fournissez des informations médicales générales sur:

Condition: {condition}

Retournez un JSON avec:
- description: description médicale générale
- common_symptoms: symptômes typiques
- general_approach: approche diagnostique générale
- when_seek_care: quand consulter
- sources: sources médicales de référence"""
        
        try:
            response = llm.invoke(prompt)
            return {"status": "fetched", "reference": response.content, "condition": condition}
        except Exception as e:
            return {"status": "error", "error": str(e), "condition": condition}
    
    @tool
    def detect_red_flags(symptoms_text: str) -> dict:
        """Detect red flags (warning signs) in symptoms."""
        prompt = f"""Analysez ce texte de symptômes et identifiez les red flags (signes d'alerte):

Texte: {symptoms_text}

Retournez un JSON avec:
- red_flags_detected: true/false
- urgency_level: low/medium/high/critical
- specific_flags: liste des signes d'alerte spécifiques
- immediate_action: action immédiate recommandée
- ed_indications: indications pour aller aux urgences"""
        
        try:
            response = llm.invoke(prompt)
            return {"status": "analyzed", "red_flags": response.content, "text": symptoms_text}
        except Exception as e:
            return {"status": "error", "error": str(e), "text": symptoms_text}


mcp = MCPClient()
