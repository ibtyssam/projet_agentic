from langchain.tools import tool
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0.7)


@tool
def generer_synthese(qa: str) -> str:
    """Generate a preliminary clinical summary from patient dialogue."""
    prompt = f"""Analyze le dialogue patient suivant et génère une synthèse clinique préliminaire:

{qa}

La synthèse doit inclure:
1. Symptômes clés identifiés
2. Orientation clinique préliminaire (prudente et générale)
3. Red flags identifiés (le cas échéant)
4. Éléments nécessitant clarification
5. Recommandations intermédiaires générales"""
    
    return llm.invoke(prompt).content


@tool
def recommandations_interim(symptomes: str) -> str:
    """Generate interim care recommendations based on symptoms."""
    prompt = f"""Basé sur les symptômes suivants, générer des recommandations prudentes de soins intermédiaires:

Symptômes: {symptomes}

Recommandations doivent inclure:
- Repos/activité
- Hydratation
- Surveillance (signes d'alerte)
- Quand chercher des soins d'urgence"""
    
    return llm.invoke(prompt).content
