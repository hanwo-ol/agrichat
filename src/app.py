import streamlit as st

def main():
    st.set_page_config(page_title="AgriChat - Smart Farm Assistant", page_icon="🌾", layout="wide")

    st.title("🌾 AgriChat: 스마트 농업 솔루션")
    
    # Sidebar for Navigation
    st.sidebar.title("메뉴")
    menu = st.sidebar.radio("이동", [
        "홈 (Home)", 
        "작물 재배/관리 (Production)", 
        "환경/기상 (Environment)", 
        "학술/연구 (Academic)", 
        "경영/유통 (Management)"
    ])

    # Initialize Session State for Persona
    if 'persona' not in st.session_state:
        st.session_state['persona'] = 'beginner'

    import modules.utils as utils
    utils.render_persona_sidebar()

    # Display Content based on Menu
    if menu == "홈 (Home)":
        st.header("환영합니다!")
        
        # Chat Interface Simulation
        with st.chat_message("assistant"):
            st.write(f"안녕하세요! {st.session_state['persona']} 모드로 설정되었습니다.")
            st.write("AgriChat은 농업인을 위한 종합 솔루션을 제공합니다. 왼쪽 메뉴에서 원하시는 기능을 선택해주세요.")

    elif menu == "작물 재배/관리 (Production)":
        st.header("작물 재배 및 생육 관리")
        import modules.production as production
        
        tab1, tab2, tab3, tab4 = st.tabs(["희석 계산기", "생육 가이드", "토양 처방", "병해충 진단"])
        
        with tab1:
            production.dilution_calculator_ui()
        with tab2:
            production.growth_guide_ui()
        with tab3:
            production.soil_prescription_ui()
        with tab4:
            production.diagnosis_ui()

    elif menu == "환경/기상 (Environment)":
        st.header("농업 기상 및 환경 데이터")
        import modules.environment as environment
        
        tab1, tab2, tab3 = st.tabs(["농작업 적합도", "GDD 예측", "기상 재해 경보"])
        
        with tab1:
            environment.weather_suitability_ui()
        with tab2:
            environment.gdd_calculator_ui()
        with tab3:
            environment.disaster_alert_ui()

    elif menu == "학술/연구 (Academic)":
        st.header("학술 및 연구 지원")
        import modules.academic as academic
        
        tab1, tab2, tab3 = st.tabs(["통계 가이드", "논문 요약", "용어 사전"])
        
        with tab1:
            academic.stats_guide_ui()
        with tab2:
            st.write("준비 중...")
        with tab3:
            academic.term_dictionary_ui()

    elif menu == "경영/유통 (Management)":
        st.header("농업 경영 및 유통")
        import modules.management as management
        
        tab1, tab2 = st.tabs(["도매 시장 가격", "정부 보조사업"])
        
        with tab1:
            management.wholesale_price_ui()
        with tab2:
            management.subsidy_ui()

if __name__ == "__main__":
    main()
