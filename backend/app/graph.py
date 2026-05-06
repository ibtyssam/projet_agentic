from langgraph.graph import StateGraph, END
from .state import MedicalState
from .nodes.supervisor import superviseur
from .nodes.diagnostic_agent import diagnostic_agent
from .nodes.physician_review import physician_review
from .nodes.report_agent import report_agent


def router(etat: MedicalState) -> str:
    """Route vers le prochain nœud basé sur l'état"""
    return etat.get("next", "superviseur")


def construire_graphe():
    """Construit et compile le graphe LangGraph - Conforme au cahier des charges"""
    workflow = StateGraph(MedicalState)
    
    # Ajouter les nœuds avec les noms exacts du cahier des charges
    workflow.add_node("superviseur", superviseur)
    workflow.add_node("diagnostic_agent", diagnostic_agent)
    workflow.add_node("physician_review", physician_review)
    workflow.add_node("report_agent", report_agent)
    
    # Point d'entrée
    workflow.set_entry_point("superviseur")
    
    # Arêtes conditionnelles depuis superviseur
    workflow.add_conditional_edges("superviseur", router, {
        "diagnostic_agent": "diagnostic_agent",
        "physician_review": "physician_review",
        "report_agent": "report_agent",
        "FINISH": END,
    })
    
    # Arêtes de retour vers superviseur
    workflow.add_edge("diagnostic_agent", "superviseur")
    workflow.add_edge("physician_review", "superviseur")
    workflow.add_edge("report_agent", "superviseur")
    
    return workflow.compile()


# Graphe compilé
graphe = construire_graphe()
