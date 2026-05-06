

import streamlit as st
from api_client import api_client


def afficher_historique():
    st.title("Historique des Sessions")
    
    try:
        resp = api_client.list_sessions()
        sessions = resp.get("sessions", [])
        count = resp.get("count", 0)
        
        st.markdown(f"**Total**: {count} sessions enregistrées")
        
        if not sessions:
            st.info("Aucune session enregistrée")
            return
        
        st.markdown("---")
        
        for session in sessions:
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                st.markdown(f"**ID**: `{session['thread_id'][:12]}...`")
            
            with col2:
                st.markdown(f"**Plainte**: {session.get('plainte', 'N/A')}")
            
            with col3:
                etape = session.get('etape', '?')
                if etape == 'rapport':
                    st.markdown(f"✓ {etape}")
                elif etape == 'medecin':
                    st.markdown(f"⊙ {etape}")
                else:
                    st.markdown(f"• {etape}")
            
            st.markdown("---")
    
    except Exception as e:
        st.error(f"Erreur: {e}")
    
    if st.button("← Retour"):
        st.session_state.page = "accueil"
        st.rerun()


if __name__ == "__main__":
    afficher_historique()
