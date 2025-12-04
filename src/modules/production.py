import streamlit as st

def dilution_calculator_ui():
    st.subheader("🧪 농약/비료 희석 계산기")
    
    col1, col2 = st.columns(2)
    with col1:
        water_volume = st.number_input("물 용량 (리터)", min_value=0.0, value=20.0, step=1.0)
    with col2:
        dilution_ratio = st.number_input("희석 배수 (배)", min_value=1.0, value=500.0, step=100.0)
    
    if st.button("계산하기"):
        if dilution_ratio > 0:
            amount_needed_ml = (water_volume * 1000) / dilution_ratio
            st.success(f"필요한 약제/비료 양: **{amount_needed_ml:.2f} ml (cc)**")
            
            st.info(f"""
            💡 **팁:** 
            - 20L 한 말 통 기준, {dilution_ratio}배 희석 시 약 {amount_needed_ml:.1f}ml를 넣으세요.
            - 일반적인 뚜껑 하나는 약 5~10ml 입니다 (제품마다 다름).
            """)
        else:
            st.error("희석 배수는 0보다 커야 합니다.")

def growth_guide_ui():
    st.subheader("🌱 작물 생육 단계별 가이드")
    
    crop = st.selectbox("작물 선택", ["고추", "토마토", "배추", "벼"])
    stage = st.select_slider("생육 단계", options=["파종/육묘", "정식", "생육기", "개화/결실", "수확"])
    
    guides = {
        "고추": {
            "파종/육묘": "온도 25-30도 유지, 과습 주의.",
            "정식": "늦서리 피해 없도록 5월 상순 권장. 지주대 설치.",
            "생육기": "곁순 제거(방아다리 아래). 웃거름 1차 시비.",
            "개화/결실": "탄저병 예방 위주 방제. 칼슘 결핍 주의.",
            "수확": "붉은 고추 적기 수확. 건조 관리."
        },
        "토마토": {
            "파종/육묘": "일조량 확보 중요.",
            "정식": "이랑 높게, 배수 관리 철저.",
            "생육기": "곁순 지속 제거. 유인 작업.",
            "개화/결실": "수정벌 혹은 토마토톤 처리.",
            "수확": "완숙 토마토는 색이 90% 이상 들었을 때."
        }
        # Add more logic or defaults
    }
    
    info = guides.get(crop, {}).get(stage, "해당 단계의 정보가 없습니다.")
    st.info(f"**[{crop} - {stage}] 핵심 작업:**\n\n{info}")

def soil_prescription_ui():
    st.subheader("💊 토양 검정 및 비료 처방")
    st.write("토양 검정 결과를 입력하시면 부족한 비료 성분을 추천합니다.")

    col1, col2 = st.columns(2)
    with col1:
        ph = st.number_input("산도 (pH)", 0.0, 14.0, 6.0)
        om = st.number_input("유기물 (OM, %)", 0.0, 10.0, 2.5)
    with col2:
        ec = st.number_input("전기전도도 (EC, ds/m)", 0.0, 10.0, 2.0)
        crop_type = st.selectbox("대상 작물", ["과채류", "엽채류", "수도작"])

    if st.button("처방 받기"):
        recommendations = []
        
        # Simple Logic (Mock)
        if ph < 5.5:
            recommendations.append("📉 **산도 낮음:** 석회질 비료를 사용하여 pH를 교정하세요.")
        elif ph > 7.5:
            recommendations.append("📈 **산도 높음:** 산성 비료 사용이 필요할 수 있습니다.")
            
        if om < 2.0:
            recommendations.append("🍂 **유기물 부족:** 퇴비를 10a당 1,000kg 이상 살포하세요.")
            
        if ec > 4.0:
            recommendations.append("⚡ **염류 집적 주의:** 관수를 통해 염류를 씻어내거나 제염 작물을 재배하세요.")
            
        if not recommendations:
            st.success("✅ 토양 상태가 전반적으로 양호합니다. 표준 시비량을 준수하세요.")
        else:
            st.warning("⚠️ **처방 결과:**")
            for rec in recommendations:
                st.write(rec)

def diagnosis_ui():
    st.subheader("📸 병해충 이미지 진단")
    
    # Multimodal Hint
    st.info("💡 **팁:** 현장에서 스마트폰으로 바로 찍어 올리시면 더 정확합니다.")
    
    st.write("작물의 잎이나 병변 부위 사진을 업로드하세요. (Mock 기능)")
    
    uploaded_file = st.file_uploader("이미지 선택", type=["jpg", "png", "jpeg"])
    
    if uploaded_file is not None:
        st.image(uploaded_file, caption="업로드된 사진", width=300)
        
        with st.spinner("AI 분석 중..."):
            # Mock Process
            import time
            time.sleep(1.5) 
            
            st.success("✅ 분석 완료!")
            
            st.error("🚨 **진단 결과: 고추 탄저병 (Anthracnose)**")
            st.write("**확률:** 92%")
            
            st.info("""
            **📋 처방 및 방제법:**
            1. **친환경:** 석회보르도액 살포, 병든 과실 즉시 제거 및 소각.
            2. **화학적 방제:** 비 오기 전후로 보호 살균제(디티아논 등) 살포.
            """)
