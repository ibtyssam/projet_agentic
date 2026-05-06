from langchain.tools import tool


def generer_questions_adaptees(plainte: str) -> list:
    questions = []
    plainte_lower = plainte.lower()
    
    questions.append(f"Concernant '{plainte}', pouvez-vous décrire précisément votre symptôme?")
    
    if any(word in plainte_lower for word in ["tete", "mal de tete", "cephalee", "migraine"]):
        questions.extend([
            "La douleur est-elle constante ou intermittente?",
            "La douleur est-elle d'un côté ou des deux côtés?",
            "Y a-t-il des nausées ou sensibilité à la lumière?"
        ])
    elif any(word in plainte_lower for word in ["fievre", "temperature", "chaud", "froid"]):
        questions.extend([
            "Quelle est votre température approximative?",
            "Avez-vous des frissons?",
            "Avez-vous d'autres symptômes (toux, mal de gorge)?"
        ])
    elif any(word in plainte_lower for word in ["douleur", "douleur", "mal"]):
        questions.extend([
            "Où exactement ressentez-vous la douleur?",
            "La douleur irradie-t-elle ailleurs?",
            "Qu'est-ce qui aggrave ou soulage la douleur?"
        ])
    else:
        questions.extend([
            "Depuis combien de temps ressentez-vous cela?",
            "Est-ce votre première fois ou récurrent?",
            "Avez-vous d'autres symptômes associés?"
        ])
    
    questions.append("Avez-vous des antécédents médicaux ou prenez-vous des médicaments?")
    
    return questions[:5]


@tool
def poser_question(q: str) -> str:
    """Ask a patient a medical question and get their response."""
    print(f"\n[DOCTEUR] {q}")
    return input("[PATIENT] ")
