
import streamlit as st
from api_client import api_client
from datetime import datetime


def afficher_rapport():
    st.title("Rapport Final")
    
    thread_id = st.session_state.get("thread_id")
    
    if "rapport" not in st.session_state:
        rapport = api_client.get_rapport(thread_id)
        if rapport:
            st.session_state.rapport = rapport
        else:
            st.session_state.rapport = generer_rapport_demo()
    
    rapport = st.session_state.rapport
    
    st.markdown(f"""
    **Date**: {datetime.now().strftime("%d/%m/%Y %H:%M")}
    **Session**: {thread_id[:8]}...
    """)
    
    st.markdown("---")
    st.markdown("### Rapport")
    st.write(rapport)
    
    st.markdown("---")
    
    with st.expander("Résumé"):
        st.markdown(f"**Plainte**: {st.session_state.get('plainte')}")
        st.markdown(f"**Traitement**: {st.session_state.get('traitement')}")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Nouvelle Consultation", use_container_width=True):
            st.session_state.clear()
            st.session_state.page = "accueil"
            st.rerun()
    
    with col2:
        st.download_button(
            "Télécharger (TXT)",
            generer_texte(rapport),
            file_name=f"rapport_{thread_id[:8]}.txt",
            use_container_width=True
        )


def generer_rapport_demo():
    plainte = st.session_state.get('plainte', 'Non spécifiée')
    reponses = st.session_state.get('reponses', [])
    traitement = st.session_state.get('traitement', 'À déterminer')
    notes = st.session_state.get('notes_medecin', '')
    
    rapport_texte = f"""## Rapport de Consultation Médicale

### Plainte Principale
{plainte}

### Antécédents
{st.session_state.get('antecedents', 'Aucun')}

### Réponses à l'Entretien Clinique
"""
    
    for i, reponse in enumerate(reponses, 1):
        rapport_texte += f"\n{i}. {reponse}"
    
    rapport_texte += f"""

### Observations Médicales
{notes if notes else 'Aucune observation additionnelle'}

### Plan de Traitement
{traitement}

### Date de Consultation
{datetime.now().strftime("%d/%m/%Y à %H:%M")}
"""
    
    return rapport_texte


def generer_texte(rapport):
    return f"""RAPPORT DE CONSULTATION MÉDICALE
=======================================

{rapport}
"""


if __name__ == "__main__":
    afficher_rapport()
