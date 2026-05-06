from ..state import MedicalState


def physician_review(etat: MedicalState) -> MedicalState:
    print("\nSYNTHESE DIAGNOSTIC:")
    print(etat.get("diagnostic_summary", "Non disponible"))
    print("\nSOINS INTERMEDIAIRES RECOMMANDES:")
    print(etat.get("interim_care", "Non disponible"))
    print("\nENTRETIEN PATIENT:")
    for i, (q, r) in enumerate(zip(etat.get("questions", []), etat.get("reponses", [])), 1):
        print(f"Q{i}: {q}")
        print(f"R{i}: {r}")
        print()
    
    etat["physician_notes"] = input("Vos observations cliniques: ")
    etat["physician_treatment"] = input("Traitement / Conduite à tenir: ")
    
    return etat
