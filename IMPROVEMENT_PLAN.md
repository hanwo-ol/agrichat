# 발전 방안 (Improvement Plan)

## Initial State
- Project started.
- Basic documentation created.

## Improvements Needed (Log)
- **Iter 1:** Main app structure is too simple. Need to modularize code into `src/modules/`.
- **Iter 1:** The `발전_방안.md` creation failed due to filename encoding, switched to `IMPROVEMENT_PLAN.md`.
- **Iter 2:** Dilution calculator assumes standard liquid density. Should add option for solid (g) vs liquid (ml).
- **Iter 3:** Growth guide data is hardcoded and limited to a few crops. Should be loaded from JSON/CSV or external API.
- **Iter 4:** Soil prescription is generic. It should calculate exact N-P-K fertilizer weight based on the deficit.
- **Iter 5:** Image diagnosis is completely mocked. Need to integrate a real ML model (e.g., ResNet trained on PlantVillage) or an API.
- **Iter 6:** Weather data is hardcoded (Mock). Needs real-time API integration (e.g., Korea Meteorological Administration API).
- **Iter 7:** GDD Calculator uses a static accumulated value. It needs to calculate actual GDD from historical weather data starting from the sowing date.
- **Iter 8:** Disaster alerts are hardcoded. Should connect to Public Data Portal (Open API) for real-time alerts.
- **Iter 9:** Stats guide is limited to basic ANOVA. Should include advanced methods like PCA or Survival Analysis.
- **Iter 10:** Dictionary search requires exact match. Needs fuzzy search (Levenshtein distance) for better UX.
- **Iter 11:** Price data is mock. Need to integrate KAMIS (aT) Open API for real-time auction data.
- **Iter 12:** Subsidy database is manual. Should build a crawler for 'Agrix' or local gov websites.
- **Iter 13:** Persona selection only changes a variable. Individual functions need to check `st.session_state['persona']` to alter their output style.
- **Iter 14:** Multimodal features (Voice, Camera) are limited by the web interface. A mobile app wrapper might be better for field usage.
- **Iter 15:** Added `requirements.txt` and `.gitignore` for better repository hygiene. Refactored Home to use `st.chat_message` to better align with the "Chatbot" concept.

## Future Roadmap (Final Reflection)
1. **Conversational Interface:** Fully transition from "Dashboard Tabs" to a "Conversational UI" where users ask questions ("배추 시세 어때?") and the bot calls the relevant module tool.
2. **Backend Integration:** Replace all mock data with real APIs (Weather, Market Price, Subsidies).
2. **AI Model Deployment:** Train and deploy a CNN model for disease diagnosis.
4. **User Auth & Persistence:** Save user farm data (crop, location) for personalized recommendations. (Addressed Critique #4, #9)
5. **Voice Interface:** Integrate STT/TTS for hands-free operation in the field. (Addressed Critique #2)
6. **Detailed Calculations:** Enhance calculators to support solid/powder types and precise fertilizer weights. (Addressed Critique #10, #12)
7. **Interactive Analysis:** Allow users to upload CSVs for in-app statistical analysis instead of just showing code. (Addressed Critique #14)
8. **Notification System:** Implement push notifications for critical weather alerts. (Addressed Critique #20)
