import streamlit as st
import pandas as pd
import random

def wholesale_price_ui():
    st.subheader("💰 농산물 도매 시장 가격 (실시간)")
    
    st.info("서울 가락시장 기준 (Mock Data)")
    
    # Mock Data
    data = {
        "품목": ["배추", "무", "양파", "건고추", "마늘"],
        "등급": ["특", "특", "상", "특", "상"],
        "단위": ["10kg", "20kg", "1kg", "600g", "1kg"],
        "오늘 시세": [12000, 15000, 1200, 18000, 6000],
        "등락률": ["🔺 500", "🔻 200", "-", "🔺 1000", "🔻 50"]
    }
    
    df = pd.DataFrame(data)
    
    # Highlight
    def highlight_change(val):
        color = 'red' if '🔺' in val else 'blue' if '🔻' in val else 'black'
        return f'color: {color}'

    st.dataframe(df.style.map(highlight_change, subset=['등락률']), use_container_width=True)
    
    st.caption("출처: 농넷 (농산물유통정보)")

def subsidy_ui():
    st.subheader("🏛️ 정부 보조사업 매칭")
    
    col1, col2 = st.columns(2)
    with col1:
        region = st.selectbox("지역 선택", ["경기", "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주"])
    with col2:
        category = st.selectbox("분야 선택", ["청년농", "스마트팜", "귀농귀촌", "친환경"])
        
    st.divider()
    
    # Mock Database
    subsidies = [
        {"title": "청년후계농 영농정착지원사업", "region": "전국", "category": "청년농", "desc": "월 최대 110만원 정착지원금 지급"},
        {"title": "스마트팜 ICT 확산 사업", "region": "전국", "category": "스마트팜", "desc": "시설 현대화 자금 50% 보조"},
        {"title": "귀농 농업창업 및 주택구입지원", "region": "전국", "category": "귀농귀촌", "desc": "창업자금 3억원 융자 (1.5%)"},
        {"title": "제주형 친환경 비료 지원", "region": "제주", "category": "친환경", "desc": "유기질 비료 포대당 1000원 추가 보조"}
    ]
    
    matched = [s for s in subsidies if (s['region'] == region or s['region'] == "전국") and s['category'] == category]
    
    if matched:
        for s in matched:
            with st.container(border=True):
                st.markdown(f"### {s['title']}")
                st.write(f"**지역:** {s['region']} | **분야:** {s['category']}")
                st.write(s['desc'])
                st.button("상세 공고 보기", key=s['title'])
    else:
        st.info("조건에 맞는 보조사업이 없습니다.")
