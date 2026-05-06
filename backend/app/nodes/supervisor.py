from ..state import MedicalState


def superviseur(etat: MedicalState) -> MedicalState:
    if not etat.get("diagnostic_summary"):
        etat["next"] = "diagnostic_agent"
    elif not etat.get("physician_treatment"):
        etat["next"] = "physician_review"
    elif not etat.get("final_report"):
        etat["next"] = "report_agent"
    else:
        etat["next"] = "FINISH"
    return etat
