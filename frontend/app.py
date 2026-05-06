"""
Application Streamlit - Système Médical Multi-Agents
Démarrer: streamlit run frontend/app.py
"""

import streamlit as st
from page_accueil import afficher_accueil
from page_consultation import afficher_consultation
from page_medecin import afficher_revue_medecin
from page_rapport import afficher_rapport
from page_historique import afficher_historique


# Configuration
st.set_page_config(
    page_title="Système Médical Multi-Agents",
    page_icon=":hospital:",
    layout="wide"
)

# Sidebar
with st.sidebar:
    st.markdown("### Navigation")
    if "thread_id" in st.session_state:
        st.info(f"Session: {st.session_state.thread_id[:8]}...")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Historique", use_container_width=True):
            st.session_state.page = "historique"
            st.rerun()
    
    with col2:
        if st.button("Réinitialiser", use_container_width=True):
            st.session_state.clear()
            st.rerun()
    
    st.markdown("---")
    st.markdown("""
    ### À Propos
    
    Projet académique - Orientation clinique assistée par IA
    
    Technologies:
    - LangGraph
    - FastAPI
    - Streamlit
    """)


# Initialiser page
if "page" not in st.session_state:
    st.session_state.page = "accueil"


# Router
if st.session_state.page == "accueil":
    afficher_accueil()
elif st.session_state.page == "consultation":
    afficher_consultation()
elif st.session_state.page == "medecin":
    afficher_revue_medecin()
elif st.session_state.page == "rapport":
    afficher_rapport()
elif st.session_state.page == "historique":
    afficher_historique()
else:
    st.error("Page inconnue")
    st.session_state.page = "accueil"
    st.rerun()


