from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class MedicalState(TypedDict, total=False):
    """État partagé du système multi-agents médical - Conforme au cahier des charges"""
    messages: Annotated[list, add_messages]
    next: Literal["diagnostic_agent", "physician_review", "report_agent", "FINISH"]
    question_count: int
    questions: list
    reponses: list
    interim_care: str
    diagnostic_summary: str
    physician_treatment: str
    physician_notes: str
    final_report: str
    plainte_principale: str
    antecedents: str
