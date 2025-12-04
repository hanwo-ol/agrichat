import streamlit as st

def stats_guide_ui():
    st.subheader("📊 농업 실험 통계 가이드")
    st.write("농학 실험에서 자주 사용되는 통계 분석 기법의 코드 예시를 제공합니다.")
    
    analysis_type = st.selectbox("분석 기법 선택", ["완전임의배치법(CRD) - ANOVA", "난괴법(RCBD)", "회귀분석(Regression)"])
    language = st.radio("언어 선택", ["R", "Python"])
    
    code = ""
    if analysis_type == "완전임의배치법(CRD) - ANOVA":
        if language == "R":
            code = """
# Data Preparation
# response: 수확량, treatment: 처리구
data <- read.csv("experiment_data.csv")

# ANOVA
model <- aov(response ~ treatment, data = data)
summary(model)

# Post-hoc Test (Tukey)
TukeyHSD(model)
            """
        else:
            code = """
import pandas as pd
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Data Preparation
df = pd.read_csv("experiment_data.csv")

# ANOVA
model = ols('response ~ C(treatment)', data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)
print(anova_table)
            """
    
    elif analysis_type == "난괴법(RCBD)":
        if language == "R":
            code = """
# RCBD assumes blocks
model <- aov(response ~ treatment + block, data = data)
summary(model)
            """
        else:
            code = """
# RCBD in Python
model = ols('response ~ C(treatment) + C(block)', data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)
print(anova_table)
            """
    
    st.code(code, language=language.lower())
    st.info("💡 위 코드를 복사하여 데이터 파일 경로만 수정해서 사용하세요.")

def term_dictionary_ui():
    st.subheader("📚 농업 용어 사전")
    
    # Mock Database
    terms = {
        "관수": "작물 생육에 필요한 수분을 인위적으로 토양에 공급하는 작업.",
        "시비": "작물의 성장을 돕기 위해 비료나 퇴비를 주는 일.",
        "정식": "온상에서 기른 모종을 밭에 옮겨 심는 일 (아주심기).",
        "순치기": "식물의 곁순이나 자라난 가지를 잘라내는 작업.",
        "연작장해": "같은 종류의 작물을 같은 땅에 계속 이어 짓기 할 때 생육이 불량해지는 현상."
    }
    
    search_term = st.text_input("용어 검색")
    
    if search_term:
        result = terms.get(search_term)
        if result:
            st.success(f"**{search_term}:** {result}")
        else:
            st.warning("검색 결과가 없습니다.")
    
    with st.expander("전체 용어 보기"):
        for k, v in terms.items():
            st.markdown(f"- **{k}:** {v}")
