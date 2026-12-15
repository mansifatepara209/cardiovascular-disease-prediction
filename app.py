# import streamlit as st
# import pickle
# import numpy as np

# # ---------------- PAGE CONFIG ----------------
# st.set_page_config(
#     page_title="Heart Disease Predictor",
#     page_icon="🫀",
#     layout="wide"
# )

# # ---------------- CUSTOM CSS ----------------
# st.markdown("""
# <style>
# html, body, [class*="css"] {
#     background-color: #eef2f7 !important;
#     color: #0f172a !important;
#     font-family: 'Segoe UI', sans-serif;
# }

# .card {
#     background: #ffffff;
#     padding: 28px;
#     border-radius: 14px;
#     border: 1px solid #e5e7eb;
# }

# .header {
#     text-align: center;
#     padding: 20px 0 30px 0;
# }

# .header h1 {
#     font-size: 34px;
#     font-weight: 800;
#     color: #1e40af;
# }

# .header p {
#     font-size: 15px;
#     color: #475569;
# }

# .section-title {
#     font-size: 18px;
#     font-weight: 700;
#     margin-bottom: 18px;
#     color: #1f2937;
# }

# .stButton > button {
#     background: linear-gradient(135deg, #2563eb, #1e40af);
#     color: white;
#     font-size: 16px;
#     font-weight: 700;
#     border-radius: 10px;
#     padding: 10px;
# }

# .stButton > button:hover {
#     background: linear-gradient(135deg, #1e40af, #1e3a8a);
# }

# .result-card {
#     text-align: center;
#     padding: 35px;
# }

# .status {
#     font-size: 32px;
#     font-weight: 900;
#     margin: 20px 0;
# }

# .low {
#     color: #15803d;
# }

# .high {
#     color: #b91c1c;
# }

# .badge {
#     display: inline-block;
#     padding: 6px 16px;
#     border-radius: 999px;
#     font-size: 14px;
#     font-weight: 700;
# }

# .badge-low {
#     background: #dcfce7;
#     color: #166534;
# }

# .badge-high {
#     background: #fee2e2;
#     color: #7f1d1d;
# }
# </style>
# """, unsafe_allow_html=True)

# # ---------------- LOAD MODEL ----------------
# try:
#     with open("model_new.pkl", "rb") as file:
#         model = pickle.load(file)
#         print("New model loaded successfully!")
#         print(type(model))
# except FileNotFoundError:
#     st.error("❌ model.pkl not found. Train the model first.")
#     st.stop()

# # ---------------- HEADER ----------------
# st.markdown("""
# <div class="header">
#     <h1>🫀 Heart Disease Prediction System</h1>
#     <p>Professional AI-powered cardiovascular risk assessment</p>
# </div>
# """, unsafe_allow_html=True)

# # ---------------- LAYOUT ----------------
# left, right = st.columns([3, 2])

# # ================= INPUT PANEL =================
# with left:
#     st.markdown("<div class='card'>", unsafe_allow_html=True)
#     st.markdown("<div class='section-title'>Patient Information</div>", unsafe_allow_html=True)

#     c1, c2, c3 = st.columns(3)
#     age = c1.number_input("Age", 10, 100, 55)
#     gender_txt = c2.selectbox("Gender", ["Female", "Male"])
#     height = c3.number_input("Height (cm)", 50, 250, 165)

#     c4, c5, c6 = st.columns(3)
#     weight = c4.number_input("Weight (kg)", 10, 200, 75)
#     ap_hi = c5.number_input("Systolic BP", 50, 250, 140)
#     ap_lo = c6.number_input("Diastolic BP", 30, 150, 90)

#     c7, c8, c9 = st.columns(3)
#     chol_txt = c7.selectbox("Cholesterol", ["Normal", "Above Normal", "Well Above Normal"])
#     gluc_txt = c8.selectbox("Glucose", ["Normal", "Above Normal", "Well Above Normal"])
#     active_txt = c9.selectbox("Physical Activity", ["No", "Yes"])

#     c10, c11 = st.columns(2)
#     smoke_txt = c10.selectbox("Smoking", ["No", "Yes"])
#     alco_txt = c11.selectbox("Alcohol Consumption", ["No", "Yes"])

#     st.markdown("<br>", unsafe_allow_html=True)
#     predict = st.button("🔍 Predict Heart Disease", use_container_width=True)

#     st.markdown("</div>", unsafe_allow_html=True)

# # ================= RESULT PANEL =================
# with right:
#     st.markdown("<div class='card result-card'>", unsafe_allow_html=True)
#     st.markdown("<div class='section-title'>Health Risk Assessment</div>", unsafe_allow_html=True)

#     if predict:
#         # Encoding
#         gender = 1 if gender_txt == "Female" else 2
#         cholesterol = {"Normal": 1, "Above Normal": 2, "Well Above Normal": 3}[chol_txt]
#         gluc = {"Normal": 1, "Above Normal": 2, "Well Above Normal": 3}[gluc_txt]
#         smoke = 1 if smoke_txt == "Yes" else 0
#         alco = 1 if alco_txt == "Yes" else 0
#         active = 1 if active_txt == "Yes" else 0

#         features = np.array([[age, gender, height, weight,
#                                ap_hi, ap_lo, cholesterol,
#                                gluc, smoke, alco, active]])

#         prediction = model.predict(features)[0]
#         probability = model.predict_proba(features)[0][1] * 100

#         st.divider()

#         if prediction == 1:
#             st.markdown("<div class='status high'>HIGH RISK</div>", unsafe_allow_html=True)
#             st.markdown("<span class='badge badge-high'>Heart Disease Detected</span>", unsafe_allow_html=True)
#             st.write(f"**Risk Probability:** {probability:.2f}%")
#         else:
#             st.markdown("<div class='status low'>LOW RISK</div>", unsafe_allow_html=True)
#             st.markdown("<span class='badge badge-low'>Healthy Heart</span>", unsafe_allow_html=True)
#             st.write(f"**Health Confidence:** {100 - probability:.2f}%")

#     else:
#         st.info("Please fill patient details and click **Predict Heart Disease**")

#     st.markdown("</div>", unsafe_allow_html=True)




import streamlit as st
import pickle
import numpy as np

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Heart Disease Prediction System",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------- CUSTOM CSS ----------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Poppins:wght@600;700;800&display=swap');

:root {
    --bg-main: #EEF4FF;
    --surface: #FFFFFF;
    --primary: #2563EB;
    --navy: #102A71;
    --accent: #38BDF8;
    --text-dark: #0F172A;
    --text-muted: #475569;
    --border-soft: #CBD5E1;
}

/* Force light canvas & dark text everywhere */
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"], .main {
    background: linear-gradient(180deg, #E8F1FF 0%, #F4F7FC 45%, #EEF6FF 100%) !important;
    color: #0F172A !important;
    font-family: 'Inter', 'Poppins', -apple-system, BlinkMacSystemFont, sans-serif !important;
    overflow-x: hidden !important;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
    display: none !important;
}
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 0px !important;
}

.block-container {
    width: 100% !important;
    max-width: 1280px !important;
    padding-top: clamp(1rem, 2.5vw, 1.75rem) !important;
    padding-bottom: clamp(2rem, 4vw, 3rem) !important;
    padding-left: clamp(0.75rem, 3vw, 2rem) !important;
    padding-right: clamp(0.75rem, 3vw, 2rem) !important;
}

/* Animations */
@keyframes pulseBeat {
    0%, 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.55); }
    50% { transform: scale(1.06); box-shadow: 0 0 0 14px rgba(56, 189, 248, 0); }
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* ---------------- HERO SECTION ---------------- */
.hero-box {
    position: relative;
    overflow: hidden;
    background: linear-gradient(125deg, #0F256E 0%, #1D4ED8 48%, #0284C7 82%, #0EA5E9 100%);
    border-radius: clamp(18px, 2.5vw, 24px);
    padding: clamp(20px, 3.5vw, 38px) clamp(18px, 3.5vw, 40px);
    color: #FFFFFF !important;
    box-shadow: 0 20px 42px -14px rgba(16, 42, 113, 0.42);
    border: 1px solid rgba(255, 255, 255, 0.22);
    animation: fadeUp 0.45s ease-out;
    margin-bottom: clamp(14px, 2.2vw, 22px);
}

.hero-box::before {
    content: "";
    position: absolute;
    left: -50px;
    bottom: -70px;
    width: 230px;
    height: 230px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.38) 0%, rgba(99, 102, 241, 0) 70%);
    pointer-events: none;
}

.hero-box::after {
    content: "";
    position: absolute;
    right: -40px;
    top: -50px;
    width: 280px;
    height: 280px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(56, 189, 248, 0.36) 0%, rgba(56, 189, 248, 0) 70%);
    pointer-events: none;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(186, 230, 253, 0.45);
    color: #E0F2FE !important;
    font-size: clamp(10.5px, 1.2vw, 12px);
    font-weight: 700;
    letter-spacing: 0.08em;
    padding: 6px 14px;
    border-radius: 999px;
    margin-bottom: 14px;
    text-transform: uppercase;
    max-width: 100%;
    flex-wrap: wrap;
}

.hero-title-row {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 8px;
}

.hero-heart {
    width: clamp(46px, 6vw, 56px);
    height: clamp(46px, 6vw, 56px);
    border-radius: 16px;
    background: linear-gradient(135deg, rgba(255,255,255,0.24), rgba(56,189,248,0.22));
    border: 1px solid rgba(255, 255, 255, 0.35);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: clamp(22px, 3vw, 29px);
    animation: pulseBeat 2.2s infinite;
    flex-shrink: 0;
}

.hero-title {
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(22px, 3.4vw, 38px);
    font-weight: 800;
    line-height: 1.15;
    margin: 0;
    color: #FFFFFF !important;
    word-break: break-word;
}

.hero-subtitle {
    font-size: clamp(13.5px, 1.5vw, 15.5px);
    color: #E0F2FE !important;
    margin: 8px 0 0 0;
    max-width: 740px;
    line-height: 1.55;
}

.hero-ecg {
    margin-top: 16px;
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    color: #BAE6FD !important;
    font-size: clamp(11.5px, 1.3vw, 12.5px);
    font-weight: 600;
}

.ecg-line {
    height: 3px;
    flex: 1;
    min-width: 60px;
    max-width: 260px;
    background: linear-gradient(90deg, #38BDF8, #818CF8, rgba(56, 189, 248, 0.05));
    border-radius: 999px;
}

/* ---------------- STAT CARDS ---------------- */
.stat-card {
    background: #FFFFFF;
    border-radius: 18px;
    padding: clamp(14px, 2vw, 22px);
    border: 1px solid #DBEAFE;
    box-shadow: 0 10px 26px -12px rgba(37, 99, 235, 0.16);
    display: flex;
    align-items: center;
    gap: 14px;
    transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
    margin-bottom: 16px;
    height: calc(100% - 16px);
}

.stat-card:hover {
    transform: translateY(-3px);
    border-color: #60A5FA;
    box-shadow: 0 16px 32px -12px rgba(37, 99, 235, 0.24);
}

.stat-card.blue-accent {
    border-top: 4px solid #2563EB;
}
.stat-card.indigo-accent {
    border-top: 4px solid #4F46E5;
}
.stat-card.sky-accent {
    border-top: 4px solid #0284C7;
}

.stat-icon {
    width: clamp(42px, 4.5vw, 50px);
    height: clamp(42px, 4.5vw, 50px);
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: clamp(19px, 2.2vw, 23px);
    flex-shrink: 0;
}

.stat-icon.blue {
    background: linear-gradient(135deg, #DBEAFE, #EFF6FF);
    border: 1px solid #93C5FD;
}
.stat-icon.indigo {
    background: linear-gradient(135deg, #E0E7FF, #EEF2FF);
    border: 1px solid #A5B4FC;
}
.stat-icon.sky {
    background: linear-gradient(135deg, #E0F2FE, #F0F9FF);
    border: 1px solid #7DD3FC;
}

.stat-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #64748B !important;
    margin-bottom: 3px;
}

.stat-value {
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(15px, 1.7vw, 19px);
    font-weight: 700;
    color: #102A71 !important;
    line-height: 1.2;
}

/* ---------------- NATIVE CONTAINER CARDS ---------------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF !important;
    border: 1px solid #DBEAFE !important;
    border-radius: clamp(16px, 2vw, 20px) !important;
    padding: clamp(10px, 1.8vw, 16px) !important;
    box-shadow: 0 12px 32px -14px rgba(16, 42, 113, 0.12) !important;
}

.panel-heading {
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(18px, 2vw, 22px);
    font-weight: 700;
    color: #102A71 !important;
    margin: 0 0 4px 0;
}

.panel-caption {
    font-size: clamp(12.5px, 1.3vw, 13.5px);
    color: #475569 !important;
    margin: 0 0 14px 0;
}

/* Colorful Section Headers */
.form-section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(13.5px, 1.5vw, 15px);
    font-weight: 700;
    padding: 10px 14px;
    border-radius: 12px;
    margin: 16px 0 12px 0;
}

.sec-personal {
    background: linear-gradient(90deg, #EFF6FF 0%, #DBEAFE 100%);
    color: #1E3A8A !important;
    border-left: 5px solid #2563EB;
}

.sec-bp {
    background: linear-gradient(90deg, #F0F9FF 0%, #E0F2FE 100%);
    color: #0C4A6E !important;
    border-left: 5px solid #0284C7;
}

.sec-health {
    background: linear-gradient(90deg, #EEF2FF 0%, #E0E7FF 100%);
    color: #312E81 !important;
    border-left: 5px solid #4F46E5;
}

.sec-lifestyle {
    background: linear-gradient(90deg, #ECFDF5 0%, #D1FAE5 100%);
    color: #065F46 !important;
    border-left: 5px solid #059669;
}

/* ---------------- FIX STREAMLIT DARK INPUTS & STEPPERS ---------------- */
.stNumberInput label, .stSelectbox label,
.stNumberInput label p, .stSelectbox label p {
    color: #0F172A !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}

/* Tooltip icon (?) */
[data-testid="stTooltipIcon"] svg {
    fill: #64748B !important;
    color: #64748B !important;
}

/* Number Input Wrapper & Field */
[data-testid="stNumberInputContainer"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 11px !important;
    overflow: hidden;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

[data-testid="stNumberInputContainer"]:focus-within {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.16) !important;
}

[data-testid="stNumberInputContainer"] input {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    border: none !important;
}

[data-testid="stNumberInputContainer"] input::placeholder {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
    opacity: 1 !important;
}

/* Fix dark +/- stepper buttons */
[data-testid="stNumberInputStepDown"],
[data-testid="stNumberInputStepUp"],
[data-testid="stNumberInputContainer"] button {
    background-color: #EFF6FF !important;
    color: #1D4ED8 !important;
    border-left: 1px solid #DBEAFE !important;
    min-width: 34px !important;
    transition: background-color 0.15s ease !important;
}

[data-testid="stNumberInputStepDown"]:hover,
[data-testid="stNumberInputStepUp"]:hover,
[data-testid="stNumberInputContainer"] button:hover {
    background-color: #DBEAFE !important;
    color: #102A71 !important;
}

[data-testid="stNumberInputContainer"] button svg {
    fill: #1D4ED8 !important;
    color: #1D4ED8 !important;
}

/* Fix dark Selectbox dropdowns */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 11px !important;
    min-height: 44px;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.stSelectbox [data-baseweb="select"] > div:hover {
    border-color: #60A5FA !important;
}

.stSelectbox [data-baseweb="select"] > div:focus-within {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.16) !important;
}

.stSelectbox [data-baseweb="select"] span,
.stSelectbox [data-baseweb="select"] div,
.stSelectbox [data-baseweb="select"] input {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: 600 !important;
    background-color: transparent !important;
}

.stSelectbox [data-baseweb="select"] svg {
    fill: #2563EB !important;
    color: #2563EB !important;
}

/* Dropdown Popover Menu */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="menu"],
ul[role="listbox"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14) !important;
}

ul[role="listbox"] li,
[data-baseweb="menu"] li {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    font-weight: 500 !important;
}

ul[role="listbox"] li:hover,
[data-baseweb="menu"] li:hover,
ul[role="listbox"] li[aria-selected="true"] {
    background-color: #EFF6FF !important;
    color: #1D4ED8 !important;
    font-weight: 600 !important;
}

/* ---------------- PREDICT BUTTON ---------------- */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #102A71 0%, #2563EB 52%, #0284C7 100%) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-family: 'Poppins', 'Inter', sans-serif !important;
    font-size: clamp(14.5px, 1.6vw, 16px) !important;
    font-weight: 700 !important;
    letter-spacing: 0.02em;
    border: none !important;
    border-radius: 13px !important;
    padding: 14px 20px !important;
    min-height: 48px !important;
    margin-top: 14px;
    box-shadow: 0 12px 24px -8px rgba(37, 99, 235, 0.55) !important;
    transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 16px 30px -8px rgba(16, 42, 113, 0.65) !important;
    filter: brightness(1.06);
}

.stButton > button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* ---------------- RESULT CARDS ---------------- */
.empty-result-box {
    background: linear-gradient(135deg, #F8FAFC 0%, #EFF6FF 60%, #E0F2FE 100%);
    border: 2px dashed #93C5FD;
    border-radius: 18px;
    padding: clamp(24px, 4vw, 36px) clamp(16px, 3vw, 24px);
    text-align: center;
    color: #334155 !important;
    margin-bottom: 16px;
}

.prediction-banner {
    background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 55%, #E0F2FE 100%);
    border: 1.5px solid #93C5FD;
    border-radius: 18px;
    padding: clamp(20px, 3vw, 26px) clamp(14px, 2.5vw, 20px);
    text-align: center;
    margin-bottom: 16px;
    box-shadow: 0 10px 24px -12px rgba(37, 99, 235, 0.25);
}

.class-pill {
    display: inline-block;
    background: linear-gradient(90deg, #102A71, #2563EB);
    color: #FFFFFF !important;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 6px 16px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.class-heading {
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(26px, 3.6vw, 34px);
    font-weight: 800;
    color: #102A71 !important;
    margin: 4px 0 8px 0;
}

.class-subtext {
    font-size: clamp(12.5px, 1.35vw, 13.5px);
    color: #334155 !important;
    margin: 0;
}

.class-subtext code {
    background: #FFFFFF;
    color: #1D4ED8 !important;
    padding: 2px 7px;
    border-radius: 6px;
    border: 1px solid #BFDBFE;
    font-weight: 600;
}

.prob-box {
    background: linear-gradient(135deg, #FFFFFF 0%, #F8FAFC 100%);
    border: 1.5px solid #DBEAFE;
    border-radius: 16px;
    padding: clamp(14px, 2vw, 18px) clamp(14px, 2.2vw, 20px);
    margin-bottom: 10px;
}

.prob-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
}

.prob-title {
    font-size: clamp(13px, 1.4vw, 14px);
    font-weight: 700;
    color: #1E293B !important;
}

.prob-value {
    font-family: 'Poppins', 'Inter', sans-serif;
    font-size: clamp(18px, 2.2vw, 22px);
    font-weight: 800;
    color: #2563EB !important;
}

/* Custom Colorful Progress Bar */
.progress-track {
    width: 100%;
    height: 12px;
    background: #E2E8F0;
    border-radius: 999px;
    overflow: hidden;
    margin-top: 10px;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #2563EB 0%, #0284C7 55%, #38BDF8 100%);
    border-radius: 999px;
    transition: width 0.45s ease;
}

/* ---------------- FIX DARK EXPANDER ---------------- */
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #BFDBFE !important;
    border-radius: 15px !important;
    overflow: hidden !important;
    margin-top: 12px !important;
}

[data-testid="stExpander"] details,
[data-testid="stExpander"] summary {
    background: linear-gradient(90deg, #EFF6FF 0%, #E0F2FE 100%) !important;
    color: #102A71 !important;
    font-weight: 700 !important;
    padding: 10px 14px !important;
}

[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: #102A71 !important;
    font-weight: 700 !important;
}

[data-testid="stExpander"] summary svg {
    fill: #2563EB !important;
    color: #2563EB !important;
}

[data-testid="stExpanderDetails"] {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    padding: clamp(10px, 1.8vw, 14px) !important;
}

.table-responsive {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
}

/* Custom High-Contrast Summary Table */
.summary-table {
    width: 100%;
    min-width: 280px;
    border-collapse: collapse;
    font-size: clamp(12px, 1.3vw, 13px);
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #DBEAFE;
}

.summary-table thead th {
    background: linear-gradient(90deg, #102A71, #2563EB);
    color: #FFFFFF !important;
    text-align: left;
    padding: 9px 11px;
    font-weight: 700;
    white-space: nowrap;
}

.summary-table tbody td {
    padding: 8px 11px;
    border-bottom: 1px solid #E2E8F0;
    color: #0F172A !important;
    font-weight: 500;
}

.summary-table tbody tr:nth-child(even) {
    background-color: #F8FAFC;
}

.summary-table tbody tr:hover {
    background-color: #EFF6FF;
}

.encoded-pill {
    display: inline-block;
    background: #DBEAFE;
    color: #1E40AF !important;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 11.5px;
    white-space: nowrap;
}

/* ---------------- DISCLAIMER CARD ---------------- */
.disclaimer-card {
    background: linear-gradient(135deg, #F0F9FF 0%, #EFF6FF 100%);
    border: 1px solid #BAE6FD;
    border-left: 5px solid #0284C7;
    border-radius: 15px;
    padding: clamp(13px, 2vw, 16px) clamp(14px, 2.2vw, 18px);
    margin-top: 16px;
}

.disclaimer-title {
    font-size: 13.5px;
    font-weight: 700;
    color: #102A71 !important;
    margin-bottom: 5px;
}

.disclaimer-text {
    font-size: clamp(12px, 1.3vw, 12.8px);
    color: #334155 !important;
    line-height: 1.55;
    margin: 0;
}

/* ---------------- FOOTER ---------------- */
.app-footer {
    margin-top: clamp(20px, 3vw, 30px);
    padding: clamp(14px, 2vw, 18px) clamp(16px, 2.5vw, 24px);
    background: linear-gradient(90deg, #FFFFFF 0%, #EFF6FF 100%);
    border: 1px solid #DBEAFE;
    border-radius: 16px;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    font-size: clamp(12px, 1.3vw, 13px);
    color: #475569 !important;
}

.app-footer strong {
    color: #102A71 !important;
}

/* Tablet & Small Laptop Breakpoint */
@media (max-width: 992px) {
    .stat-card {
        margin-bottom: 12px;
        height: auto;
    }
}

/* Mobile Breakpoint */
@media (max-width: 640px) {
    .hero-title-row {
        gap: 12px;
    }
    .hero-ecg {
        margin-top: 12px;
        font-size: 11px;
    }
    .ecg-line {
        display: none;
    }
    .stat-card {
        padding: 13px 14px;
        gap: 12px;
        margin-bottom: 10px;
    }
    .form-section-header {
        margin: 14px 0 10px 0;
        padding: 8px 12px;
    }
    .app-footer {
        flex-direction: column;
        align-items: flex-start;
        gap: 6px;
    }
}
</style>
""",
    unsafe_allow_html=True,
)


# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_ml_model(filepath: str = "model_new.pkl"):
    with open(filepath, "rb") as file:
        return pickle.load(file)


model = None
model_load_error = None

try:
    model = load_ml_model("model_new.pkl")
    print("New model loaded successfully!")
    print(type(model))
except FileNotFoundError:
    model_load_error = "Model file `model_new.pkl` was not found in the project folder."
except Exception as exc:
    model_load_error = f"Unable to load `model_new.pkl`: {exc}"


# ---------------- HERO SECTION ----------------
st.markdown(
    """
<div class="hero-box">
    <div class="hero-badge">✦ AI • MACHINE LEARNING • HEALTHCARE</div>
    <div class="hero-title-row">
        <div class="hero-heart">🫀</div>
        <h1 class="hero-title">Cardiovascular Health Assessment</h1>
    </div>
    <p class="hero-subtitle">
        AI-powered cardiovascular classification using machine learning. Enter clinical and lifestyle parameters
        to generate a real-time classification from the Heart Disease Prediction System.
    </p>
    <div class="hero-ecg">
        <span>💓 Heart Disease Prediction System</span>
        <div class="ecg-line"></div>
        <span>Interactive ML Inference</span>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------- DASHBOARD STATISTICS ----------------
s1, s2, s3 = st.columns(3)

with s1:
    st.markdown(
        """
    <div class="stat-card blue-accent">
        <div class="stat-icon blue">🧠</div>
        <div>
            <div class="stat-label">Project Type</div>
            <div class="stat-value">AI / ML</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with s2:
    st.markdown(
        """
    <div class="stat-card indigo-accent">
        <div class="stat-icon indigo">🌳</div>
        <div>
            <div class="stat-label">Algorithm</div>
            <div class="stat-value">Decision Tree Classifier</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with s3:
    st.markdown(
        """
    <div class="stat-card sky-accent">
        <div class="stat-icon sky">📋</div>
        <div>
            <div class="stat-label">Model Inputs</div>
            <div class="stat-value">11 Parameters</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

if model_load_error:
    st.error(f"❌ {model_load_error}")
    st.info("Place `model_new.pkl` alongside `app.py` and run `python -m streamlit run app.py`.")
    st.stop()

# ---------------- MAIN DASHBOARD LAYOUT ----------------
left_col, right_col = st.columns([1.45, 1.0], gap="large")

# ================= PATIENT INFORMATION FORM =================
with left_col:
    with st.container(border=True):
        st.markdown('<div class="panel-heading">Patient Information</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="panel-caption">Complete all four parameter groups below before running model prediction.</div>',
            unsafe_allow_html=True,
        )

        # 1. Personal Information
        st.markdown('<div class="form-section-header sec-personal">👤 Personal Information</div>', unsafe_allow_html=True)
        p1, p2 = st.columns(2)
        with p1:
            age = st.number_input(
                "Age",
                min_value=10,
                max_value=100,
                value=55,
                step=1,
                placeholder="e.g., 55",
                help="Enter patient age in years (10 - 100).",
            )
            height = st.number_input(
                "Height (cm)",
                min_value=50,
                max_value=250,
                value=165,
                step=1,
                placeholder="e.g., 165",
                help="Enter standing height in centimeters.",
            )
        with p2:
            gender_txt = st.selectbox(
                "Gender",
                options=["Female", "Male"],
                index=0,
                help="Select patient gender.",
            )
            weight = st.number_input(
                "Weight (kg)",
                min_value=10,
                max_value=200,
                value=75,
                step=1,
                placeholder="e.g., 75",
                help="Enter body weight in kilograms.",
            )

        # 2. Blood Pressure
        st.markdown('<div class="form-section-header sec-bp">🩺 Blood Pressure</div>', unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            ap_hi = st.number_input(
                "Systolic BP",
                min_value=50,
                max_value=250,
                value=140,
                step=1,
                placeholder="e.g., 140",
                help="Systolic blood pressure reading (mm Hg).",
            )
        with b2:
            ap_lo = st.number_input(
                "Diastolic BP",
                min_value=30,
                max_value=150,
                value=90,
                step=1,
                placeholder="e.g., 90",
                help="Diastolic blood pressure reading (mm Hg).",
            )

        # 3. Health Indicators
        st.markdown('<div class="form-section-header sec-health">🧪 Health Indicators</div>', unsafe_allow_html=True)
        h1, h2 = st.columns(2)
        with h1:
            chol_txt = st.selectbox(
                "Cholesterol",
                options=["Normal", "Above Normal", "Well Above Normal"],
                index=0,
                help="Select cholesterol level category.",
            )
        with h2:
            gluc_txt = st.selectbox(
                "Glucose",
                options=["Normal", "Above Normal", "Well Above Normal"],
                index=0,
                help="Select fasting glucose level category.",
            )

        # 4. Lifestyle Information
        st.markdown('<div class="form-section-header sec-lifestyle">🏃 Lifestyle Information</div>', unsafe_allow_html=True)
        l1, l2 = st.columns(2)
        with l1:
            active_txt = st.selectbox(
                "Physical Activity",
                options=["No", "Yes"],
                index=0,
                help="Regular physical activity status.",
            )
            smoke_txt = st.selectbox(
                "Smoking",
                options=["No", "Yes"],
                index=0,
                help="Current smoking status.",
            )
        with l2:
            alco_txt = st.selectbox(
                "Alcohol Consumption",
                options=["No", "Yes"],
                index=0,
                help="Alcohol consumption status.",
            )

        predict_clicked = st.button("💓 Predict Heart Disease", use_container_width=True)


# ================= PREDICTION RESULTS PANEL =================
with right_col:
    with st.container(border=True):
        st.markdown('<div class="panel-heading">Health Risk Assessment</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="panel-caption">Model output generated from the loaded Decision Tree classifier.</div>',
            unsafe_allow_html=True,
        )

        # Preserve exact input encoding & feature ordering
        gender = 1 if gender_txt == "Female" else 2
        cholesterol = {"Normal": 1, "Above Normal": 2, "Well Above Normal": 3}[chol_txt]
        gluc = {"Normal": 1, "Above Normal": 2, "Well Above Normal": 3}[gluc_txt]
        smoke = 1 if smoke_txt == "Yes" else 0
        alco = 1 if alco_txt == "Yes" else 0
        active = 1 if active_txt == "Yes" else 0

        features = np.array(
            [[age, gender, height, weight, ap_hi, ap_lo, cholesterol, gluc, smoke, alco, active]]
        )

        if predict_clicked:
            try:
                raw_prediction = model.predict(features)[0]
                try:
                    predicted_class = int(raw_prediction)
                except (TypeError, ValueError):
                    predicted_class = raw_prediction

                class_1_prob = None
                if hasattr(model, "predict_proba"):
                    proba_row = model.predict_proba(features)[0]
                    if hasattr(model, "classes_"):
                        classes_list = list(model.classes_)
                        target_idx = None
                        for idx, cls_val in enumerate(classes_list):
                            if cls_val == 1 or str(cls_val) == "1":
                                target_idx = idx
                                break
                        if target_idx is not None:
                            class_1_prob = float(proba_row[target_idx])
                    elif len(proba_row) > 1:
                        class_1_prob = float(proba_row[1])

                st.markdown(
                    f"""
                    <div class="prediction-banner">
                        <div class="class-pill">Model Classification</div>
                        <div class="class-heading">Class {predicted_class}</div>
                        <p class="class-subtext">
                            Returned directly by <code>model.predict()</code> (no unverified clinical label mapping assumed).
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if class_1_prob is not None:
                    pct_value = max(0.0, min(100.0, class_1_prob * 100.0))
                    st.markdown(
                        f"""
                        <div class="prob-box">
                            <div class="prob-header">
                                <span class="prob-title">Predicted Probability for Class 1</span>
                                <span class="prob-value">{pct_value:.2f}%</span>
                            </div>
                            <div class="progress-track">
                                <div class="progress-fill" style="width: {pct_value:.2f}%;"></div>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                else:
                    st.info("Probability scores are unavailable for this model configuration.")

            except Exception as exc:
                st.error(f"❌ Prediction failed: {exc}")

        else:
            st.markdown(
                """
                <div class="empty-result-box">
                    <div style="font-size: 40px; margin-bottom: 10px;">🩺</div>
                    <div style="font-weight: 700; color: #102A71; font-size: 16.5px; margin-bottom: 6px;">
                        Awaiting Prediction
                    </div>
                    <div style="font-size: 13.5px;">
                        Adjust the patient parameters on the left and click <strong>Predict Heart Disease</strong>
                        to view the model classification and probability readout.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Expandable Patient Input Summary Table
        rows_data = [
            ("Age", age, features[0][0]),
            ("Gender", gender_txt, features[0][1]),
            ("Height (cm)", height, features[0][2]),
            ("Weight (kg)", weight, features[0][3]),
            ("Systolic BP", ap_hi, features[0][4]),
            ("Diastolic BP", ap_lo, features[0][5]),
            ("Cholesterol", chol_txt, features[0][6]),
            ("Glucose", gluc_txt, features[0][7]),
            ("Physical Activity", active_txt, features[0][8]),
            ("Smoking", smoke_txt, features[0][9]),
            ("Alcohol Consumption", alco_txt, features[0][10]),
        ]
        table_rows_html = "".join(
            f"<tr><td>{param}</td><td>{val}</td><td><span class='encoded-pill'>{enc}</span></td></tr>"
            for param, val, enc in rows_data
        )

        with st.expander("🔍 View Patient Input Details", expanded=predict_clicked):
            st.markdown(
                f"""
                <div class="table-responsive">
                    <table class="summary-table">
                        <thead>
                            <tr>
                                <th>Parameter</th>
                                <th>Selected Value</th>
                                <th>Encoded</th>
                            </tr>
                        </thead>
                        <tbody>
                            {table_rows_html}
                        </tbody>
                    </table>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # Educational Disclaimer Card
        st.markdown(
            """
            <div class="disclaimer-card">
                <div class="disclaimer-title">⚠️ Educational Disclaimer</div>
                <p class="disclaimer-text">
                    This application provides an <strong>educational machine learning classification</strong> for academic
                    demonstration purposes only. It is <strong>not a medical diagnosis</strong>, clinical screening tool,
                    or substitute for professional medical advice. Always consult a qualified healthcare provider
                    for health concerns.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ---------------- FOOTER ----------------
st.markdown(
    """
<div class="app-footer">
    <div><strong>🫀 Heart Disease Prediction System</strong> • Streamlit &amp; Scikit-Learn Dashboard</div>
    <div>Educational ML Project • Run via <code>python -m streamlit run app.py</code></div>
</div>
""",
    unsafe_allow_html=True,
)