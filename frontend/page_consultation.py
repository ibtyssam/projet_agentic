"""Écran de consultation - Questions patient adaptées"""

import streamlit as st
from api_client import api_client


def afficher_consultation():
    st.title("Entretien Clinique")
    
    thread_id = st.session_state.get("thread_id")
    plainte = st.session_state.get("plainte")
    
    st.markdown(f"**Plainte**: {plainte}")
    st.markdown("---")
    
    if "questions" not in st.session_state:
        try:
            resp = api_client.get_consultation_questions(thread_id)
            if "error" not in resp:
                st.session_state.questions = resp.get("questions", [])
            else:
                st.error(f"Erreur: {resp['error']}")
                return
        except Exception as e:
            st.error(f"Impossible de récupérer les questions: {e}")
            return
    
    questions = st.session_state.get("questions", [])
    
    if not questions:
        st.warning("Aucune question disponible")
        return
    
    if "reponses" not in st.session_state:
        st.session_state.reponses = {}
    
    st.info(f"Répondez aux {len(questions)} questions cliniques adaptées à votre cas")
    
    for i, question in enumerate(questions, 1):
        st.markdown(f"**Q{i}**: {question}")
        st.session_state.reponses[f"q{i}"] = st.text_area(
            label=f"Réponse Q{i}",
            key=f"reponse_{i}",
            height=60,
            label_visibility="collapsed"
        )
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Retour"):
            st.session_state.page = "accueil"
            st.rerun()
    
    with col2:
        if st.button("Continuer", type="primary", use_container_width=True):
            reponses_ok = [v.strip() for v in st.session_state.reponses.values() if v.strip()]
            if len(reponses_ok) < len(questions):
                st.error(f"Répondez aux {len(questions)} questions")
                return
            
            try:
                reponses_list = [st.session_state.reponses[f"q{i}"] for i in range(1, len(questions) + 1)]
                resp = api_client.enregistrer_reponses(thread_id, reponses_list)
                
                if "error" not in resp:
                    st.session_state.page = "medecin"
                    st.rerun()
                else:
                    st.error(f"Erreur: {resp['error']}")
            except Exception as e:
                st.error(f"Erreur lors de l'envoi: {e}")


if __name__ == "__main__":
    afficher_consultation()
