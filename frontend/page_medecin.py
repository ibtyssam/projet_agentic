
import streamlit as st
from api_client import api_client


def afficher_revue_medecin():
    st.title("Revue Médecin")
    
    thread_id = st.session_state.get("thread_id")
    
    st.markdown(f"**Plainte**: {st.session_state.get('plainte')}")
    st.markdown("---")
    
    if "consultation_state" not in st.session_state:
        try:
            state = api_client.get_consultation_state(thread_id)
            if state and "error" not in state:
                st.session_state.consultation_state = state
            else:
                st.warning("Impossible de charger les données de la consultation")
        except Exception as e:
            st.warning(f"Erreur: {e}")
    
    state = st.session_state.get("consultation_state", {})
    
    st.markdown("### Synthèse Diagnostic")
    synthese = state.get("synthese", "En cours de génération...")
    st.info(synthese if synthese else "Données non disponibles")
    
    st.markdown("### Questions et Réponses")
    questions = state.get("questions", [])
    reponses = state.get("reponses", [])
    
    for q, r in zip(questions, reponses):
        st.markdown(f"**Q**: {q}")
        st.markdown(f"**R**: {r}")
    
    st.markdown("---")
    st.markdown("### Votre Avis Médical")
    
    notes = st.text_area(
        "Observations cliniques",
        placeholder="Vos observations...",
        height=80,
        label_visibility="collapsed"
    )
    
    traitement = st.text_area(
        "Traitement ou conduite à tenir",
        placeholder="Ex: Repos, paracétamol, beaucoup d'eau...",
        height=80,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Retour"):
            st.session_state.page = "consultation"
            st.rerun()
    
    with col2:
        if st.button("Générer Rapport", type="primary", use_container_width=True):
            if not traitement.strip():
                st.error("Entrez un traitement/conduite")
                return
            
            try:
                resp = api_client.enregistrer_validation_medecin(thread_id, notes, traitement)
                if "error" not in resp:
                    st.session_state.notes_medecin = notes
                    st.session_state.traitement = traitement
                    st.session_state.page = "rapport"
                    st.rerun()
                else:
                    st.error(f"Erreur: {resp['error']}")
            except Exception as e:
                st.error(f"Erreur lors de l'envoi: {e}")


if __name__ == "__main__":
    afficher_revue_medecin()

