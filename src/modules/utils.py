import streamlit as st

def render_persona_sidebar():
    st.sidebar.divider()
    st.sidebar.subheader("👤 사용자 설정 (Persona)")
    
    # Toggle
    mode = st.sidebar.radio("모드 선택", ["초보 농업인 (Beginner)", "전문 농업인/연구원 (Expert)"], index=0 if st.session_state['persona'] == 'beginner' else 1)
    
    new_persona = 'beginner' if "초보" in mode else 'expert'
    
    if new_persona != st.session_state['persona']:
        st.session_state['persona'] = new_persona
        st.rerun()
        
    if st.session_state['persona'] == 'beginner':
        st.sidebar.info("🌱 **초보 모드:** 쉬운 용어와 상세한 설명으로 안내합니다.")
    else:
        st.sidebar.success("🎓 **전문가 모드:** 전문 용어 사용, 데이터 중심, 요약된 정보.")

def get_text(key, default_text):
    # This is a placeholder for a more complex text management system
    # potentially fetching different strings based on session_state['persona']
    return default_text
