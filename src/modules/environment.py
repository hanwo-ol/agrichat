import streamlit as st
import random

def weather_suitability_ui():
    st.subheader("🌦️ 농작업 적합도 (Weather Suitability)")
    
    # Multimodal / Location context
    col_loc, col_btn = st.columns([3, 1])
    with col_loc:
        st.write("📍 **현재 위치:** 경상남도 진주시 (자동 감지됨)")
    with col_btn:
        st.button("🔄 위치 갱신")

    st.caption("※ GPS 기반 현장 기상 데이터를 분석합니다.")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("기온", "24.5 °C", "1.2 °C")
    col2.metric("습도", "65 %", "-5 %")
    col3.metric("풍속", "4.2 m/s", "0.5 m/s")
    
    st.divider()
    
    # Logic
    wind_speed = 4.2
    rain_prob = 10
    
    st.write("🚜 **오늘의 농작업 가이드:**")
    
    if wind_speed > 4.0:
        st.warning(f"🌬️ **농약 살포 주의:** 풍속이 {wind_speed}m/s로 강합니다. 약제가 비산될 수 있으니 바람이 잦아들면 작업하세요.")
    else:
        st.success("✅ **농약 살포 적합:** 바람이 잔잔하여 방제 작업에 좋습니다.")
        
    if rain_prob > 50:
        st.warning("☔ **관수 주의:** 비 예보가 있습니다. 물 주기 작업을 미루세요.")
    else:
        st.info("💧 **관수 가능:** 비 예보가 없습니다. 토양 수분을 확인하고 관수하세요.")

def gdd_calculator_ui():
    st.subheader("🌡️ 적산온도(GDD) 기반 생육 예측")
    
    st.markdown("""
    **적산온도(GDD)**는 작물이 생육하는 데 필요한 열량을 누적한 값입니다.
    $$ GDD = \sum (T_{avg} - T_{base}) $$
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        base_temp = st.number_input("기준 온도 (Base Temp, °C)", value=10.0)
        start_date = st.date_input("파종일/발아일")
    with col2:
        target_gdd = st.number_input("목표 적산온도 (수확 등)", value=1200.0)
    
    # Mock Calculation
    current_accumulated = 850.0 # Mock value
    remaining = target_gdd - current_accumulated
    avg_daily_gain = 15.0 # Mock
    days_left = remaining / avg_daily_gain
    
    st.metric("현재 누적 적산온도", f"{current_accumulated} GDD")
    
    if remaining > 0:
        st.info(f"🏁 목표까지 약 **{int(days_left)}일** 남았습니다. (예상 수확일: {start_date})")
    else:
        st.success("🎉 목표 적산온도에 도달했습니다! 수확 적기입니다.")

def disaster_alert_ui():
    st.subheader("⚠️ 기상 재해 경보 및 대응")
    
    # Mock Alerts
    alerts = [
        {"type": "폭염", "level": "주의보", "action": "시설 하우스 차광막 설치, 환기팬 가동"},
        {"type": "태풍", "level": "관심", "action": "배수로 정비, 지주대 보강"}
    ]
    
    if not alerts:
        st.success("현재 발령된 기상 특보가 없습니다.")
    else:
        for alert in alerts:
            color = "orange" if alert["level"] == "주의보" else "red"
            st.warning(f"🚨 **[{alert['type']} {alert['level']}]** 발령")
            st.markdown(f"**💡 대응 요령:** {alert['action']}")
            
    st.info("기상청 데이터를 기반으로 실시간 업데이트됩니다. (Mock)")
