# Code Guidelines

1. **Modular Design:** Keep logic in `src/modules/` separate from UI in `src/app.py`.
2. **Language:** UI text must be in Korean. Variable names in English.
3. **Error Handling:** Use `try-except` blocks for user inputs.
4. **Documentation:** Docstrings for all functions.
5. **Streamlit:** Use `st.session_state` for state management.
6. **Persona:** Check `st.session_state['persona']` before returning text.
