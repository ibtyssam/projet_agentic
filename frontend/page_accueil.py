"""Écran d'accueil - Saisie du cas patient"""

import streamlit as st
from api_client import api_client


def afficher_accueil():
    st.title("Système Médical Multi-Agents")
    st.markdown("*Orientation clinique assistée par IA*")
    
    st.markdown("### Nouvelle Consultation")
    
    # Vérifier connexion API
    if not api_client.health_check():
        st.error("API non disponible. Vérifier que le serveur backend tourne sur http://localhost:8000")
        return
    
    col1, col2 = st.columns(2)
    
    with col1:
        plainte = st.text_area(
            "Plainte principale du patient",
            placeholder="Ex: Toux persistante",
            height=100
        )
    
    with col2:
        antecedents = st.text_area(
            "Antécédents (optionnel)",
            placeholder="Ex: Asthme, allergies...",
            height=100
        )
    
    if st.button("Démarrer la consultation", type="primary", use_container_width=True):
        if not plainte.strip():
            st.error("Veuillez entrer une plainte")
            return
        
        thread_id = api_client.create_session()
        if not thread_id:
            st.error("Erreur création de session")
            return
        
        resp = api_client.start_consultation(thread_id, plainte, antecedents)
        
        if resp and "error" not in resp:
            st.session_state.thread_id = thread_id
            st.session_state.plainte = plainte
            st.session_state.antecedents = antecedents
            st.session_state.page = "consultation"
            st.rerun()
        else:
            error_msg = resp.get("error") if resp else "Erreur inconnue"
            st.error(f"Erreur démarrage consultation: {error_msg}")


if __name__ == "__main__":
    afficher_accueil()
