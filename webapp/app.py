# import streamlit as st
# import requests
# import plotly.graph_objects as go
# from datetime import datetime

# # ═══════════════════════════════════════════
# # CONFIGURATION
# # ═══════════════════════════════════════════
# st.set_page_config(
#     page_title="DiabetAI Pro",
#     page_icon="https://em-content.zobj.net/source/apple/391/hospital_1f3e5.png",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# API_URL = "http://serving-api:8080"

# # ═══════════════════════════════════════════
# # CSS — DESIGN MEDICAL MODERNE
# # ═══════════════════════════════════════════
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

# /* ── Reset & Base ── */
# *, *::before, *::after { box-sizing: border-box; }

# .stApp {
#     background: #f0f4f8;
#     font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
# }

# section[data-testid="stSidebar"] { display: none; }
# #MainMenu, footer, header { visibility: hidden; }

# /* ── Streamlit overrides ── */
# .stTabs [data-baseweb="tab-list"] {
#     gap: 0;
#     background: white;
#     border-radius: 16px;
#     padding: 6px;
#     box-shadow: 0 1px 3px rgba(0,0,0,0.06);
#     margin-bottom: 1.5rem;
# }
# .stTabs [data-baseweb="tab"] {
#     border-radius: 12px;
#     padding: 12px 28px;
#     font-weight: 600;
#     font-size: 0.9rem;
#     color: #64748b;
#     background: transparent;
#     border: none;
#     transition: all 0.25s ease;
# }
# .stTabs [aria-selected="true"] {
#     background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
#     color: white !important;
#     box-shadow: 0 4px 12px rgba(14,165,233,0.35);
# }
# .stTabs [data-baseweb="tab-panel"] { padding: 0; }
# .stTabs [data-baseweb="tab-highlight"] { display: none; }
# .stTabs [data-baseweb="tab-border"] { display: none; }

# /* Button */
# .stButton > button {
#     background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 14px !important;
#     padding: 14px 32px !important;
#     font-weight: 700 !important;
#     font-size: 1rem !important;
#     letter-spacing: 0.02em;
#     box-shadow: 0 4px 16px rgba(14,165,233,0.35);
#     transition: all 0.3s ease !important;
# }
# .stButton > button:hover {
#     transform: translateY(-2px) !important;
#     box-shadow: 0 8px 24px rgba(14,165,233,0.45) !important;
# }
# .stButton > button:active {
#     transform: translateY(0) !important;
# }

# /* Number inputs */
# .stNumberInput > div > div > input {
#     border-radius: 12px !important;
#     border: 2px solid #e2e8f0 !important;
#     padding: 10px 14px !important;
#     font-size: 0.95rem !important;
#     transition: border-color 0.2s ease !important;
# }
# .stNumberInput > div > div > input:focus {
#     border-color: #0ea5e9 !important;
#     box-shadow: 0 0 0 3px rgba(14,165,233,0.12) !important;
# }

# /* Slider */
# .stSlider [data-baseweb="slider"] [role="slider"] {
#     background: #0ea5e9 !important;
#     border: 3px solid white !important;
#     box-shadow: 0 2px 8px rgba(14,165,233,0.4) !important;
# }

# /* Select / Radio */
# .stRadio > div { gap: 12px; }
# .stRadio label {
#     background: white;
#     border: 2px solid #e2e8f0;
#     border-radius: 12px;
#     padding: 10px 18px !important;
#     transition: all 0.2s ease;
# }

# /* ── Custom classes ── */
# .hero {
#     background: linear-gradient(135deg, #0c4a6e 0%, #0369a1 40%, #0ea5e9 100%);
#     border-radius: 24px;
#     padding: 2.5rem 2rem;
#     margin-bottom: 2rem;
#     text-align: center;
#     position: relative;
#     overflow: hidden;
#     box-shadow: 0 20px 60px rgba(12,74,110,0.3);
# }
# .hero::before {
#     content: '';
#     position: absolute;
#     top: -50%;
#     left: -50%;
#     width: 200%;
#     height: 200%;
#     background: radial-gradient(circle at 30% 70%, rgba(255,255,255,0.08) 0%, transparent 60%),
#                 radial-gradient(circle at 80% 20%, rgba(255,255,255,0.05) 0%, transparent 40%);
#     pointer-events: none;
# }
# .hero h1 {
#     font-size: 2.6rem;
#     font-weight: 800;
#     color: white;
#     margin: 0 0 8px 0;
#     letter-spacing: -0.03em;
#     position: relative;
# }
# .hero p {
#     color: rgba(255,255,255,0.8);
#     font-size: 1.05rem;
#     margin: 0;
#     font-weight: 400;
#     position: relative;
# }
# .hero-badge {
#     display: inline-flex;
#     align-items: center;
#     gap: 6px;
#     background: rgba(255,255,255,0.15);
#     backdrop-filter: blur(8px);
#     border: 1px solid rgba(255,255,255,0.2);
#     border-radius: 50px;
#     padding: 6px 16px;
#     font-size: 0.8rem;
#     color: rgba(255,255,255,0.95);
#     font-weight: 500;
#     margin-bottom: 16px;
#     position: relative;
# }

# /* Cards */
# .med-card {
#     background: white;
#     border-radius: 20px;
#     padding: 1.8rem;
#     box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
#     margin-bottom: 1rem;
#     border: 1px solid rgba(226,232,240,0.8);
#     transition: box-shadow 0.3s ease;
# }
# .med-card:hover {
#     box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 8px 32px rgba(0,0,0,0.08);
# }
# .med-card h3 {
#     margin: 0 0 6px 0;
#     font-size: 1.15rem;
#     font-weight: 700;
#     color: #0c4a6e;
# }
# .med-card .card-sub {
#     color: #94a3b8;
#     font-size: 0.85rem;
#     margin: 0 0 20px 0;
# }

# /* Health badges */
# .badge {
#     display: inline-flex;
#     align-items: center;
#     gap: 5px;
#     padding: 4px 12px;
#     border-radius: 50px;
#     font-weight: 600;
#     font-size: 0.78rem;
#     letter-spacing: 0.01em;
# }
# .badge-ok { background: #dcfce7; color: #166534; }
# .badge-warn { background: #fef3c7; color: #92400e; }
# .badge-bad { background: #fee2e2; color: #991b1b; }

# /* Results — 4 niveaux */
# .result-card {
#     border-radius: 20px;
#     padding: 2rem;
#     text-align: center;
#     animation: resultIn 0.5s ease;
#     position: relative;
#     overflow: hidden;
# }
# .result-card::before {
#     content: '';
#     position: absolute;
#     top: -40%;
#     right: -20%;
#     width: 200px;
#     height: 200px;
#     background: rgba(255,255,255,0.08);
#     border-radius: 50%;
#     pointer-events: none;
# }
# .result-card h2 {
#     margin: 0 0 4px 0;
#     font-size: 1.8rem;
#     font-weight: 800;
#     position: relative;
# }
# .result-card p {
#     margin: 0;
#     opacity: 0.9;
#     font-size: 0.95rem;
#     position: relative;
# }
# .result-card .result-emoji {
#     font-size: 2.5rem;
#     margin-bottom: 10px;
#     display: block;
#     position: relative;
# }

# .result-safe {
#     background: linear-gradient(135deg, #10b981 0%, #059669 100%);
#     color: white;
#     box-shadow: 0 12px 40px rgba(16,185,129,0.3);
# }
# .result-low {
#     background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
#     color: white;
#     box-shadow: 0 12px 40px rgba(14,165,233,0.3);
# }
# .result-moderate {
#     background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
#     color: white;
#     box-shadow: 0 12px 40px rgba(245,158,11,0.3);
# }
# .result-high {
#     background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%);
#     color: white;
#     box-shadow: 0 12px 40px rgba(239,68,68,0.3);
# }

# /* Encouragement card */
# .encourage-card {
#     background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
#     border: 2px solid #6ee7b7;
#     border-radius: 20px;
#     padding: 1.8rem;
#     margin: 1rem 0;
# }
# .encourage-card h4 {
#     color: #065f46;
#     margin: 0 0 10px 0;
#     font-size: 1.1rem;
#     font-weight: 700;
# }
# .encourage-card p {
#     color: #047857;
#     margin: 0 0 6px 0;
#     font-size: 0.92rem;
#     line-height: 1.7;
# }
# .encourage-card .tips-grid {
#     display: grid;
#     grid-template-columns: 1fr 1fr;
#     gap: 10px;
#     margin-top: 14px;
# }
# .encourage-card .tip-item {
#     background: rgba(255,255,255,0.7);
#     border-radius: 12px;
#     padding: 12px 14px;
#     display: flex;
#     align-items: center;
#     gap: 10px;
#     font-size: 0.88rem;
#     color: #065f46;
#     font-weight: 500;
# }
# .encourage-card .tip-icon {
#     font-size: 1.2rem;
#     flex-shrink: 0;
# }

# /* Warning moderate */
# .alert-moderate {
#     background: #fffbeb;
#     border: 2px solid #fde68a;
#     border-radius: 16px;
#     padding: 1.5rem;
#     margin: 1rem 0;
# }
# .alert-moderate h4 {
#     color: #92400e;
#     margin: 0 0 8px 0;
#     font-size: 1.05rem;
# }
# .alert-moderate p {
#     color: #78350f;
#     margin: 0 0 12px 0;
#     font-size: 0.9rem;
#     line-height: 1.6;
# }
# .alert-moderate .btn-moderate {
#     display: inline-flex;
#     align-items: center;
#     gap: 8px;
#     background: #f59e0b;
#     color: white !important;
#     text-decoration: none;
#     border-radius: 12px;
#     padding: 10px 20px;
#     font-weight: 700;
#     font-size: 0.9rem;
#     transition: all 0.2s ease;
#     box-shadow: 0 4px 12px rgba(245,158,11,0.3);
# }
# .alert-moderate .btn-moderate:hover {
#     transform: translateY(-1px);
#     box-shadow: 0 6px 16px rgba(245,158,11,0.4);
# }

# /* Severity bar */
# .severity-bar {
#     display: flex;
#     gap: 4px;
#     margin: 16px 0 8px 0;
#     height: 8px;
#     border-radius: 8px;
#     overflow: hidden;
# }
# .severity-bar .seg {
#     flex: 1;
#     border-radius: 4px;
#     transition: opacity 0.3s ease;
# }
# .severity-bar .seg-green { background: #10b981; }
# .severity-bar .seg-blue { background: #0ea5e9; }
# .severity-bar .seg-orange { background: #f59e0b; }
# .severity-bar .seg-red { background: #ef4444; }
# .severity-labels {
#     display: flex;
#     justify-content: space-between;
#     font-size: 0.7rem;
#     color: #94a3b8;
#     font-weight: 500;
#     margin-bottom: 12px;
# }

# /* Metric cards */
# .metric-row {
#     display: grid;
#     grid-template-columns: repeat(3, 1fr);
#     gap: 12px;
#     margin: 1rem 0;
# }
# .metric-card {
#     background: white;
#     border-radius: 16px;
#     padding: 1.2rem;
#     text-align: center;
#     border: 1px solid #e2e8f0;
# }
# .metric-card .metric-label {
#     font-size: 0.78rem;
#     color: #94a3b8;
#     font-weight: 500;
#     text-transform: uppercase;
#     letter-spacing: 0.05em;
#     margin-bottom: 4px;
# }
# .metric-card .metric-value {
#     font-size: 1.6rem;
#     font-weight: 800;
#     color: #0c4a6e;
# }
# .metric-card .metric-sub {
#     font-size: 0.75rem;
#     color: #94a3b8;
#     margin-top: 2px;
# }

# /* Alert card */
# .alert-urgent {
#     background: #fef2f2;
#     border: 2px solid #fecaca;
#     border-radius: 16px;
#     padding: 1.5rem;
#     margin: 1rem 0;
# }
# .alert-urgent h4 {
#     color: #991b1b;
#     margin: 0 0 8px 0;
#     font-size: 1.05rem;
# }
# .alert-urgent p {
#     color: #7f1d1d;
#     margin: 0 0 12px 0;
#     font-size: 0.9rem;
#     line-height: 1.6;
# }
# .alert-urgent .btn-urgent {
#     display: inline-flex;
#     align-items: center;
#     gap: 8px;
#     background: #ef4444;
#     color: white !important;
#     text-decoration: none;
#     border-radius: 12px;
#     padding: 10px 20px;
#     font-weight: 700;
#     font-size: 0.9rem;
#     transition: all 0.2s ease;
#     box-shadow: 0 4px 12px rgba(239,68,68,0.3);
# }
# .alert-urgent .btn-urgent:hover {
#     transform: translateY(-1px);
#     box-shadow: 0 6px 16px rgba(239,68,68,0.4);
# }
# .contact-grid {
#     display: grid;
#     grid-template-columns: 1fr 1fr;
#     gap: 8px;
#     margin: 12px 0;
# }
# .contact-item {
#     background: white;
#     border: 1px solid #fecaca;
#     border-radius: 10px;
#     padding: 10px 14px;
#     font-size: 0.85rem;
#     color: #991b1b;
#     font-weight: 500;
# }

# /* Recommendation */
# .reco-item {
#     display: flex;
#     align-items: flex-start;
#     gap: 12px;
#     background: #f0f9ff;
#     border-left: 4px solid #0ea5e9;
#     border-radius: 0 12px 12px 0;
#     padding: 14px 16px;
#     margin-bottom: 10px;
# }
# .reco-item .reco-icon {
#     font-size: 1.3rem;
#     flex-shrink: 0;
#     margin-top: 2px;
# }
# .reco-item .reco-text {
#     font-size: 0.9rem;
#     color: #0c4a6e;
#     line-height: 1.5;
# }
# .reco-item .reco-text strong { color: #0369a1; }

# /* History */
# .history-item {
#     display: flex;
#     align-items: center;
#     gap: 14px;
#     padding: 14px 18px;
#     border-bottom: 1px solid #f1f5f9;
#     transition: background 0.2s ease;
# }
# .history-item:last-child { border-bottom: none; }
# .history-item:hover { background: #f8fafc; }
# .history-dot {
#     width: 10px;
#     height: 10px;
#     border-radius: 50%;
#     flex-shrink: 0;
# }
# .history-dot.safe { background: #10b981; box-shadow: 0 0 8px rgba(16,185,129,0.4); }
# .history-dot.danger { background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.4); }
# .history-info { flex: 1; }
# .history-info .history-time {
#     font-size: 0.8rem;
#     color: #94a3b8;
#     font-weight: 500;
# }
# .history-info .history-status {
#     font-size: 0.92rem;
#     font-weight: 600;
#     color: #1e293b;
# }
# .history-info .history-detail {
#     font-size: 0.8rem;
#     color: #94a3b8;
# }

# /* Feedback */
# .feedback-success {
#     background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
#     border: 1px solid #a7f3d0;
#     border-radius: 14px;
#     padding: 1.2rem;
#     text-align: center;
#     color: #065f46;
#     font-weight: 600;
# }

# /* Footer */
# .app-footer {
#     text-align: center;
#     padding: 2rem 0 1rem 0;
#     color: #94a3b8;
#     font-size: 0.8rem;
#     line-height: 1.8;
# }
# .app-footer a { color: #0ea5e9; text-decoration: none; }

# /* Info grid */
# .info-grid {
#     display: grid;
#     grid-template-columns: 1fr 1fr;
#     gap: 12px;
#     margin: 16px 0;
# }
# .info-item {
#     background: #f0f9ff;
#     border-radius: 12px;
#     padding: 14px;
#     border: 1px solid #e0f2fe;
# }
# .info-item .info-label {
#     font-size: 0.75rem;
#     color: #0369a1;
#     font-weight: 600;
#     text-transform: uppercase;
#     letter-spacing: 0.05em;
#     margin-bottom: 4px;
# }
# .info-item .info-val {
#     font-size: 0.9rem;
#     color: #0c4a6e;
#     font-weight: 500;
# }

# /* About — Architecture */
# .archi-flow {
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     gap: 0;
#     flex-wrap: wrap;
#     margin: 20px 0 12px 0;
# }
# .archi-step {
#     display: flex;
#     flex-direction: column;
#     align-items: center;
#     gap: 6px;
#     padding: 14px 18px;
#     background: #f0f9ff;
#     border-radius: 14px;
#     border: 1px solid #e0f2fe;
#     min-width: 110px;
#     text-align: center;
#     transition: transform 0.2s ease;
# }
# .archi-step:hover { transform: translateY(-2px); }
# .archi-step .archi-icon { font-size: 1.6rem; }
# .archi-step .archi-name {
#     font-size: 0.82rem;
#     font-weight: 700;
#     color: #0c4a6e;
# }
# .archi-step .archi-desc {
#     font-size: 0.7rem;
#     color: #64748b;
#     line-height: 1.3;
# }
# .archi-arrow {
#     font-size: 1.3rem;
#     color: #94a3b8;
#     padding: 0 4px;
#     flex-shrink: 0;
# }

# /* Threshold table */
# .threshold-table {
#     width: 100%;
#     border-collapse: separate;
#     border-spacing: 0;
#     border-radius: 14px;
#     overflow: hidden;
#     margin: 16px 0;
#     font-size: 0.88rem;
# }
# .threshold-table th {
#     background: #0c4a6e;
#     color: white;
#     font-weight: 600;
#     padding: 12px 16px;
#     text-align: left;
#     font-size: 0.8rem;
#     text-transform: uppercase;
#     letter-spacing: 0.04em;
# }
# .threshold-table td {
#     padding: 12px 16px;
#     border-bottom: 1px solid #f1f5f9;
#     color: #334155;
# }
# .threshold-table tr:last-child td { border-bottom: none; }
# .threshold-table tr:nth-child(even) td { background: #f8fafc; }
# .threshold-table .level-dot {
#     display: inline-block;
#     width: 10px;
#     height: 10px;
#     border-radius: 50%;
#     margin-right: 8px;
#     vertical-align: middle;
# }

# /* Team grid */
# .team-grid {
#     display: grid;
#     grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
#     gap: 12px;
#     margin: 16px 0;
# }
# .team-item {
#     background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
#     border-radius: 14px;
#     padding: 16px;
#     text-align: center;
#     border: 1px solid #bae6fd;
# }
# .team-item .team-avatar {
#     width: 48px;
#     height: 48px;
#     border-radius: 50%;
#     background: #0ea5e9;
#     color: white;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     font-weight: 800;
#     font-size: 1.1rem;
#     margin: 0 auto 10px auto;
# }
# .team-item .team-name {
#     font-weight: 700;
#     color: #0c4a6e;
#     font-size: 0.9rem;
# }
# .team-item .team-role {
#     font-size: 0.78rem;
#     color: #64748b;
#     margin-top: 2px;
# }

# /* Disclaimer */
# .disclaimer-box {
#     background: #fffbeb;
#     border: 1px solid #fde68a;
#     border-radius: 14px;
#     padding: 16px 20px;
#     margin: 16px 0;
#     display: flex;
#     align-items: flex-start;
#     gap: 12px;
# }
# .disclaimer-box .disc-icon { font-size: 1.3rem; flex-shrink: 0; margin-top: 2px; }
# .disclaimer-box .disc-text { font-size: 0.88rem; color: #78350f; line-height: 1.6; }

# /* Animations */
# @keyframes resultIn {
#     from { opacity: 0; transform: translateY(16px) scale(0.98); }
#     to { opacity: 1; transform: translateY(0) scale(1); }
# }
# </style>
# """, unsafe_allow_html=True)


# # ═══════════════════════════════════════════
# # FONCTIONS UTILITAIRES
# # ═══════════════════════════════════════════
# def health_badge(value, param):
#     """Retourne le HTML d'un badge de sante."""
#     thresholds = {
#         "Glucose":       {"ok": (70, 140),   "warn": (140, 180)},
#         "BloodPressure": {"ok": (60, 90),    "warn": (90, 110)},
#         "BMI":           {"ok": (18.5, 25),  "warn": (25, 30)},
#         "Insulin":       {"ok": (16, 166),   "warn": (166, 300)},
#         "Age":           {"ok": (0, 45),     "warn": (45, 60)},
#     }
#     if param not in thresholds:
#         return ""
#     t = thresholds[param]
#     if t["ok"][0] <= value <= t["ok"][1]:
#         return '<span class="badge badge-ok">Normal</span>'
#     if t["warn"][0] < value <= t["warn"][1]:
#         return '<span class="badge badge-warn">Attention</span>'
#     return '<span class="badge badge-bad">Critique</span>'


# def get_recommendations(data, prediction, probability=0.0):
#     """Genere des recommandations personnalisees basees sur les valeurs et le seuil."""
#     recs = []
#     pct = probability * 100

#     if data["Glucose"] > 140:
#         recs.append(("drop", "<strong>Glucose eleve</strong> : Reduisez les sucres raffines, privilegiez les fibres et consultez votre medecin pour un suivi glycemique."))
#     if data["BMI"] > 30:
#         recs.append(("heart", "<strong>IMC eleve</strong> : Adoptez une alimentation equilibree et une activite physique reguliere (30 min/jour minimum)."))
#     elif data["BMI"] > 25:
#         recs.append(("scale", "<strong>Surpoids</strong> : Attention a l'equilibre alimentaire. Favorisez les legumes, les proteines maigres et l'hydratation."))
#     if data["BloodPressure"] > 90:
#         recs.append(("activity", "<strong>Tension elevee</strong> : Reduisez le sel, gerez le stress et consultez votre medecin traitant."))
#     if data["Insulin"] > 200:
#         recs.append(("syringe", "<strong>Insuline elevee</strong> : Consultez un endocrinologue pour evaluation approfondie."))
#     if data["Age"] > 45 and pct >= 30:
#         recs.append(("calendar", "<strong>Facteur d'age</strong> : Apres 45 ans le risque augmente, un suivi medical annuel est recommande."))

#     # Threshold-specific recommendations
#     if pct >= 70:
#         recs.append(("syringe", "<strong>Urgence medicale</strong> : Prenez rendez-vous avec un endocrinologue ou diabetologue le plus tot possible via <a href='https://www.doctolib.fr/endocrinologue' target='_blank' style='color:#0369a1;text-decoration:underline;'>Doctolib</a>."))
#     elif pct >= 50:
#         recs.append(("calendar", "<strong>Bilan recommande</strong> : Planifiez une consultation chez votre medecin traitant dans les 2 semaines pour un bilan glycemique complet."))
#     elif pct >= 30:
#         recs.append(("check", "<strong>Surveillance</strong> : Effectuez un controle glycemique lors de votre prochaine visite chez le medecin."))

#     if not recs:
#         recs.append(("check", "<strong>Tout est en ordre</strong> : Vos parametres sont excellents. Continuez votre mode de vie sain, gardez une alimentation equilibree et restez actif !"))
#     return recs


# RECO_ICONS = {
#     "drop": "\U0001FA78",
#     "heart": "\u2764\ufe0f",
#     "scale": "\u2696\ufe0f",
#     "activity": "\U0001F4C8",
#     "syringe": "\U0001F489",
#     "calendar": "\U0001F4C5",
#     "check": "\u2705",
# }


# def build_gauge(probability):
#     """Construit la jauge de risque Plotly."""
#     fig = go.Figure(go.Indicator(
#         mode="gauge+number",
#         value=probability * 100,
#         number={"suffix": "%", "font": {"size": 42, "color": "#0c4a6e", "family": "Inter"}},
#         domain={"x": [0, 1], "y": [0, 1]},
#         gauge={
#             "axis": {"range": [0, 100], "tickwidth": 0, "tickcolor": "rgba(0,0,0,0)"},
#             "bar": {"color": "#0ea5e9", "thickness": 0.3},
#             "bgcolor": "#f1f5f9",
#             "borderwidth": 0,
#             "steps": [
#                 {"range": [0, 30], "color": "#dcfce7"},
#                 {"range": [30, 60], "color": "#fef3c7"},
#                 {"range": [60, 100], "color": "#fee2e2"},
#             ],
#             "threshold": {
#                 "line": {"color": "#ef4444", "width": 3},
#                 "thickness": 0.8,
#                 "value": probability * 100,
#             },
#         },
#     ))
#     fig.update_layout(
#         paper_bgcolor="rgba(0,0,0,0)",
#         plot_bgcolor="rgba(0,0,0,0)",
#         font={"family": "Inter"},
#         height=260,
#         margin=dict(t=30, b=10, l=30, r=30),
#     )
#     return fig


# def build_radar(data):
#     """Construit le radar de comparaison patient vs normales."""
#     labels = ["Glucose", "Tension", "IMC", "Insuline", "Age"]
#     maxes = [300, 200, 70, 1000, 120]
#     patient_vals = [
#         data["Glucose"],
#         data["BloodPressure"],
#         data["BMI"],
#         data["Insulin"],
#         data["Age"],
#     ]
#     normal_vals = [105, 75, 22, 90, 35]

#     patient_norm = [(v / m) * 100 for v, m in zip(patient_vals, maxes)]
#     normal_norm = [(v / m) * 100 for v, m in zip(normal_vals, maxes)]

#     fig = go.Figure()
#     fig.add_trace(go.Scatterpolar(
#         r=patient_norm + [patient_norm[0]],
#         theta=labels + [labels[0]],
#         fill="toself",
#         name="Patient",
#         fillcolor="rgba(14,165,233,0.15)",
#         line=dict(color="#0ea5e9", width=2.5),
#     ))
#     fig.add_trace(go.Scatterpolar(
#         r=normal_norm + [normal_norm[0]],
#         theta=labels + [labels[0]],
#         fill="toself",
#         name="Normales",
#         fillcolor="rgba(16,185,129,0.1)",
#         line=dict(color="#10b981", width=2, dash="dot"),
#     ))
#     fig.update_layout(
#         polar=dict(
#             bgcolor="rgba(0,0,0,0)",
#             radialaxis=dict(visible=True, range=[0, 100], showticklabels=False, gridcolor="#e2e8f0"),
#             angularaxis=dict(gridcolor="#e2e8f0", linecolor="#e2e8f0"),
#         ),
#         showlegend=True,
#         legend=dict(
#             orientation="h",
#             yanchor="bottom",
#             y=-0.15,
#             xanchor="center",
#             x=0.5,
#             font=dict(size=12),
#         ),
#         paper_bgcolor="rgba(0,0,0,0)",
#         plot_bgcolor="rgba(0,0,0,0)",
#         font={"family": "Inter", "color": "#334155"},
#         height=380,
#         margin=dict(t=40, b=60, l=60, r=60),
#     )
#     return fig


# # ═══════════════════════════════════════════
# # SESSION STATE
# # ═══════════════════════════════════════════
# if "history" not in st.session_state:
#     st.session_state["history"] = []

# # ═══════════════════════════════════════════
# # HEADER
# # ═══════════════════════════════════════════
# st.markdown("""
# <div class="hero">
#     <div class="hero-badge">IA Medicale &middot; v2.5</div>
#     <h1>DiabetAI Pro</h1>
#     <p>Systeme de prediction intelligent du risque de diabete</p>
# </div>
# """, unsafe_allow_html=True)


# # ═══════════════════════════════════════════
# # API STATUS (discret)
# # ═══════════════════════════════════════════
# try:
#     _health = requests.get(f"{API_URL}/health", timeout=2)
#     api_ok = _health.status_code == 200
# except Exception:
#     api_ok = False


# # ═══════════════════════════════════════════
# # ONGLETS
# # ═══════════════════════════════════════════
# tab_analyse, tab_history, tab_feedback, tab_about = st.tabs([
#     "Analyse",
#     "Historique",
#     "Feedback",
#     "A propos",
# ])


# # ─────────────────────────────────────
# # TAB 1 — ANALYSE PATIENT
# # ─────────────────────────────────────
# with tab_analyse:

#     # -- Formulaire --
#     st.markdown("""
#     <div class="med-card">
#         <h3>Donnees du patient</h3>
#         <p class="card-sub">Renseignez les parametres cliniques pour obtenir une analyse</p>
#     </div>
#     """, unsafe_allow_html=True)

#     col_left, col_right = st.columns(2, gap="large")

#     with col_left:
#         st.markdown("##### Donnees cliniques")

#         pregnancies = st.number_input(
#             "Nombre de grossesses",
#             min_value=0, max_value=20, value=1, step=1,
#             help="Nombre de fois enceinte",
#         )

#         glucose = st.number_input(
#             "Glucose (mg/dL)",
#             min_value=0, max_value=300, value=120, step=1,
#             help="Concentration de glucose plasmatique a jeun",
#         )
#         st.markdown(health_badge(glucose, "Glucose"), unsafe_allow_html=True)

#         blood_pressure = st.number_input(
#             "Pression arterielle (mm Hg)",
#             min_value=0, max_value=200, value=70, step=1,
#             help="Pression arterielle diastolique",
#         )
#         st.markdown(health_badge(blood_pressure, "BloodPressure"), unsafe_allow_html=True)

#         skin_thickness = st.number_input(
#             "Epaisseur de la peau (mm)",
#             min_value=0, max_value=100, value=20, step=1,
#             help="Epaisseur du pli cutane du triceps",
#         )

#     with col_right:
#         st.markdown("##### Donnees biometriques")

#         insulin = st.number_input(
#             "Insuline (uU/mL)",
#             min_value=0, max_value=1000, value=80, step=1,
#             help="Insuline serique 2h apres glucose",
#         )
#         st.markdown(health_badge(insulin, "Insulin"), unsafe_allow_html=True)

#         bmi = st.number_input(
#             "IMC (kg/m2)",
#             min_value=0.0, max_value=70.0, value=25.0, step=0.1,
#             help="Indice de masse corporelle",
#         )
#         st.markdown(health_badge(bmi, "BMI"), unsafe_allow_html=True)

#         dpf = st.slider(
#             "Score genetique (DPF)",
#             min_value=0.000, max_value=3.000, value=0.500, step=0.001,
#             format="%.3f",
#             help="Fonction de pedigree du diabete (0 - 3)",
#         )

#         age = st.number_input(
#             "Age (annees)",
#             min_value=1, max_value=120, value=30, step=1,
#         )
#         st.markdown(health_badge(age, "Age"), unsafe_allow_html=True)

#     # -- Bouton analyse --
#     st.markdown("")
#     predict_btn = st.button("ANALYSER LE RISQUE", use_container_width=True, type="primary")

#     # -- Traitement --
#     if predict_btn:
#         input_data = {
#             "Pregnancies": float(pregnancies),
#             "Glucose": float(glucose),
#             "BloodPressure": float(blood_pressure),
#             "SkinThickness": float(skin_thickness),
#             "Insulin": float(insulin),
#             "BMI": float(bmi),
#             "DiabetesPedigreeFunction": float(dpf),
#             "Age": float(age),
#         }

#         if not api_ok:
#             st.error("L'API n'est pas disponible. Verifiez que le conteneur serving-api est demarre.")
#             st.stop()

#         try:
#             with st.spinner("Analyse en cours..."):
#                 response = requests.post(f"{API_URL}/predict", json=input_data, timeout=10)

#             if response.status_code != 200:
#                 st.error(f"Erreur de l'API : {response.text}")
#                 st.stop()

#             result = response.json()
#             prediction = result["prediction"]
#             probability = result["probability"]

#             # ── Determine severity level based on probability thresholds ──
#             pct = probability * 100
#             if pct < 30:
#                 level = "safe"
#                 level_label = "Risque faible"
#                 level_emoji = "\u2705"
#                 level_msg = "Excellente nouvelle ! Vos parametres sont dans les normes."
#                 level_css = "result-safe"
#                 level_verdict = "Sain"
#             elif pct < 50:
#                 level = "low"
#                 level_label = "Risque modere faible"
#                 level_emoji = "\U0001F6C8"
#                 level_msg = "Quelques parametres meritent votre attention. Restez vigilant."
#                 level_css = "result-low"
#                 level_verdict = "A surveiller"
#             elif pct < 70:
#                 level = "moderate"
#                 level_label = "Risque modere eleve"
#                 level_emoji = "\u26A0\uFE0F"
#                 level_msg = "Plusieurs indicateurs sont preoccupants. Consultez un medecin."
#                 level_css = "result-moderate"
#                 level_verdict = "Consultation recommandee"
#             else:
#                 level = "high"
#                 level_label = "Risque eleve"
#                 level_emoji = "\U0001F6A8"
#                 level_msg = "Risque important detecte. Consultez un professionnel rapidement."
#                 level_css = "result-high"
#                 level_verdict = "Urgent"

#             # Save in session
#             st.session_state["last_result"] = result
#             st.session_state["last_input"] = input_data
#             st.session_state["history"].append({
#                 "time": datetime.now().strftime("%d/%m %H:%M"),
#                 "prediction": prediction,
#                 "probability": probability,
#                 "level": level,
#                 "level_label": level_label,
#                 "glucose": glucose,
#                 "bmi": bmi,
#                 "age": age,
#             })

#             # ── Result card ──
#             st.markdown("")
#             st.markdown(f"""
#             <div class="result-card {level_css}">
#                 <span class="result-emoji">{level_emoji}</span>
#                 <h2>{level_label}</h2>
#                 <p>{level_msg}</p>
#                 <p style="margin-top:10px; font-size:1.4rem; font-weight:800;">{probability:.1%}</p>
#             </div>
#             """, unsafe_allow_html=True)

#             # ── Severity bar ──
#             opacities = {"safe": [1, 0.25, 0.25, 0.25], "low": [1, 1, 0.25, 0.25], "moderate": [1, 1, 1, 0.25], "high": [1, 1, 1, 1]}
#             ops = opacities[level]
#             st.markdown(f"""
#             <div class="severity-bar">
#                 <div class="seg seg-green" style="opacity:{ops[0]}"></div>
#                 <div class="seg seg-blue" style="opacity:{ops[1]}"></div>
#                 <div class="seg seg-orange" style="opacity:{ops[2]}"></div>
#                 <div class="seg seg-red" style="opacity:{ops[3]}"></div>
#             </div>
#             <div class="severity-labels">
#                 <span>0% - Sain</span>
#                 <span>30%</span>
#                 <span>50%</span>
#                 <span>70%</span>
#                 <span>100% - Critique</span>
#             </div>
#             """, unsafe_allow_html=True)

#             # ── Metrics row ──
#             confidence = "Elevee" if probability > 0.8 or probability < 0.2 else ("Moyenne" if probability > 0.6 or probability < 0.4 else "Faible")
#             st.markdown(f"""
#             <div class="metric-row">
#                 <div class="metric-card">
#                     <div class="metric-label">Probabilite</div>
#                     <div class="metric-value">{probability:.1%}</div>
#                     <div class="metric-sub">Score du modele</div>
#                 </div>
#                 <div class="metric-card">
#                     <div class="metric-label">Verdict</div>
#                     <div class="metric-value">{level_verdict}</div>
#                     <div class="metric-sub">{level_label}</div>
#                 </div>
#                 <div class="metric-card">
#                     <div class="metric-label">Confiance</div>
#                     <div class="metric-value">{confidence}</div>
#                     <div class="metric-sub">Niveau de certitude</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#             # ── Gauge + Radar ──
#             col_g, col_r = st.columns(2)
#             with col_g:
#                 st.markdown('<div class="med-card"><h3>Jauge de risque</h3>', unsafe_allow_html=True)
#                 st.plotly_chart(build_gauge(probability), use_container_width=True, config={"displayModeBar": False})
#                 st.markdown("</div>", unsafe_allow_html=True)
#             with col_r:
#                 st.markdown('<div class="med-card"><h3>Profil vs Normales</h3>', unsafe_allow_html=True)
#                 st.plotly_chart(build_radar(input_data), use_container_width=True, config={"displayModeBar": False})
#                 st.markdown("</div>", unsafe_allow_html=True)

#             # ── Recommendations ──
#             recs = get_recommendations(input_data, prediction, probability)
#             st.markdown('<div class="med-card"><h3>Recommandations personnalisees</h3><p class="card-sub">Basees sur vos resultats</p>', unsafe_allow_html=True)
#             for icon_key, text in recs:
#                 icon = RECO_ICONS.get(icon_key, "")
#                 st.markdown(f"""
#                 <div class="reco-item">
#                     <span class="reco-icon">{icon}</span>
#                     <span class="reco-text">{text}</span>
#                 </div>
#                 """, unsafe_allow_html=True)
#             st.markdown("</div>", unsafe_allow_html=True)

#             # ── Level-based response ──
#             if level == "safe":
#                 st.markdown("""
#                 <div class="encourage-card">
#                     <h4>Felicitations, continuez comme ca !</h4>
#                     <p>
#                         Vos indicateurs de sante sont bons. Maintenez vos bonnes habitudes
#                         pour rester en forme et prevenir tout risque futur.
#                     </p>
#                     <div class="tips-grid">
#                         <div class="tip-item">
#                             <span class="tip-icon">\U0001F966</span>
#                             <span>5 fruits et legumes par jour</span>
#                         </div>
#                         <div class="tip-item">
#                             <span class="tip-icon">\U0001F3C3</span>
#                             <span>30 min d'activite physique / jour</span>
#                         </div>
#                         <div class="tip-item">
#                             <span class="tip-icon">\U0001F4A7</span>
#                             <span>1.5L d'eau par jour minimum</span>
#                         </div>
#                         <div class="tip-item">
#                             <span class="tip-icon">\U0001F634</span>
#                             <span>7 a 9h de sommeil par nuit</span>
#                         </div>
#                     </div>
#                 </div>
#                 """, unsafe_allow_html=True)

#             elif level == "low":
#                 st.markdown("""
#                 <div class="encourage-card" style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-color: #93c5fd;">
#                     <h4 style="color: #1e40af;">Restez vigilant, quelques points a surveiller</h4>
#                     <p style="color: #1e3a5f;">
#                         Vos resultats sont globalement corrects, mais certains parametres
#                         commencent a se rapprocher des seuils limites. Quelques ajustements
#                         dans votre mode de vie peuvent faire toute la difference.
#                     </p>
#                     <div class="tips-grid">
#                         <div class="tip-item" style="color: #1e40af;">
#                             <span class="tip-icon">\U0001F957</span>
#                             <span>Reduisez les sucres raffines</span>
#                         </div>
#                         <div class="tip-item" style="color: #1e40af;">
#                             <span class="tip-icon">\U0001FA7A</span>
#                             <span>Bilan sanguin annuel recommande</span>
#                         </div>
#                         <div class="tip-item" style="color: #1e40af;">
#                             <span class="tip-icon">\u2696\uFE0F</span>
#                             <span>Surveillez votre poids regulierement</span>
#                         </div>
#                         <div class="tip-item" style="color: #1e40af;">
#                             <span class="tip-icon">\U0001F9D8</span>
#                             <span>Gerez votre stress au quotidien</span>
#                         </div>
#                     </div>
#                 </div>
#                 """, unsafe_allow_html=True)

#             elif level == "moderate":
#                 st.markdown("""
#                 <div class="alert-moderate">
#                     <h4>\u26A0\uFE0F Consultation medicale recommandee</h4>
#                     <p>
#                         Plusieurs de vos indicateurs depassent les seuils normaux. Nous vous
#                         recommandons de consulter votre medecin traitant pour un bilan complet.
#                         Un diagnostic precoce permet une prise en charge efficace.
#                     </p>
#                     <div class="contact-grid">
#                         <div class="contact-item" style="border-color: #fde68a; color: #92400e;">Medecin traitant &mdash; En priorite</div>
#                         <div class="contact-item" style="border-color: #fde68a; color: #92400e;">Pharmacie &mdash; Conseil de depistage</div>
#                     </div>
#                     <a href="https://www.doctolib.fr/medecin-generaliste" target="_blank" class="btn-moderate">
#                         Prendre RDV Medecin &rarr; Doctolib
#                     </a>
#                 </div>
#                 """, unsafe_allow_html=True)

#             else:  # high
#                 st.markdown("""
#                 <div class="alert-urgent">
#                     <h4>\U0001F6A8 Action medicale urgente recommandee</h4>
#                     <p>
#                         Le systeme a detecte un risque eleve de diabete. Il est fortement
#                         recommande de consulter un specialiste (endocrinologue ou diabetologue)
#                         dans les meilleurs delais pour un diagnostic complet et une prise en charge adaptee.
#                     </p>
#                     <div class="contact-grid">
#                         <div class="contact-item">SOS Medecins &mdash; 3624</div>
#                         <div class="contact-item">SAMU &mdash; 15</div>
#                         <div class="contact-item">Pharmacie de garde &mdash; 3237</div>
#                         <div class="contact-item">Medecin traitant</div>
#                     </div>
#                     <a href="https://www.doctolib.fr/endocrinologue" target="_blank" class="btn-urgent">
#                         RDV Endocrinologue &rarr; Doctolib
#                     </a>
#                     &nbsp;&nbsp;
#                     <a href="https://www.doctolib.fr/diabetologue" target="_blank" class="btn-urgent" style="background:#b91c1c;">
#                         RDV Diabetologue &rarr; Doctolib
#                     </a>
#                     &nbsp;&nbsp;
#                     <a href="https://www.ameli.fr/assure/sante/urgence/numeros-urgence" target="_blank" class="btn-urgent" style="background:#0ea5e9; box-shadow: 0 4px 12px rgba(14,165,233,0.3);">
#                         Numeros d'urgence
#                     </a>
#                 </div>
#                 """, unsafe_allow_html=True)

#             # ── Technical details ──
#             with st.expander("Voir les details techniques (JSON)"):
#                 st.json(result)

#         except requests.exceptions.ConnectionError:
#             st.error("Impossible de contacter l'API. Verifiez que le conteneur est en cours d'execution.")
#         except Exception as e:
#             st.error(f"Erreur inattendue : {str(e)}")


# # ─────────────────────────────────────
# # TAB 2 — HISTORIQUE
# # ─────────────────────────────────────
# with tab_history:
#     st.markdown("""
#     <div class="med-card">
#         <h3>Historique des analyses</h3>
#         <p class="card-sub">Vos 10 dernieres analyses sont conservees dans la session</p>
#     </div>
#     """, unsafe_allow_html=True)

#     history = st.session_state.get("history", [])

#     if not history:
#         st.info("Aucune analyse effectuee pour le moment. Rendez-vous dans l'onglet Analyse.")
#     else:
#         LEVEL_DOTS = {"safe": "#10b981", "low": "#0ea5e9", "moderate": "#f59e0b", "high": "#ef4444"}
#         st.markdown('<div class="med-card" style="padding: 8px 0;">', unsafe_allow_html=True)
#         for entry in reversed(history[-10:]):
#             lvl = entry.get("level", "safe" if entry["prediction"] == 0 else "high")
#             lvl_label = entry.get("level_label", "Risque eleve" if entry["prediction"] == 1 else "Risque faible")
#             dot_color = LEVEL_DOTS.get(lvl, "#94a3b8")
#             st.markdown(f"""
#             <div class="history-item">
#                 <div class="history-dot" style="background:{dot_color}; box-shadow: 0 0 8px {dot_color}66;"></div>
#                 <div class="history-info">
#                     <div class="history-status">{lvl_label} &mdash; {entry["probability"]:.1%}</div>
#                     <div class="history-detail">Glucose: {entry["glucose"]} &middot; IMC: {entry["bmi"]} &middot; Age: {entry["age"]}</div>
#                 </div>
#                 <div class="history-time">{entry["time"]}</div>
#             </div>
#             """, unsafe_allow_html=True)
#         st.markdown("</div>", unsafe_allow_html=True)

#         if st.button("Effacer l'historique"):
#             st.session_state["history"] = []
#             st.rerun()


# # ─────────────────────────────────────
# # TAB 3 — FEEDBACK
# # ─────────────────────────────────────
# with tab_feedback:
#     st.markdown("""
#     <div class="med-card">
#         <h3>Ameliorer le modele</h3>
#         <p class="card-sub">Si vous connaissez le diagnostic reel, aidez-nous a ameliorer la precision du modele en envoyant un feedback.</p>
#     </div>
#     """, unsafe_allow_html=True)

#     if "last_result" not in st.session_state:
#         st.info("Effectuez d'abord une analyse dans l'onglet Analyse pour pouvoir envoyer un feedback.")
#     else:
#         last_pred = st.session_state["last_result"]["prediction"]
#         st.markdown(f"""
#         <div class="med-card">
#             <p style="margin:0; color:#64748b; font-size:0.9rem;">
#                 Derniere prediction du modele : <strong style="color:#0c4a6e;">{"Diabete" if last_pred == 1 else "Sain"}</strong>
#             </p>
#         </div>
#         """, unsafe_allow_html=True)

#         true_label = st.radio(
#             "Quel est le diagnostic reel confirme ?",
#             options=[0, 1],
#             format_func=lambda x: "Pas de diabete" if x == 0 else "Diabete confirme",
#             horizontal=True,
#         )

#         if st.button("Envoyer le feedback", use_container_width=True):
#             feedback_data = {
#                 "data": st.session_state["last_input"],
#                 "prediction": last_pred,
#                 "true_label": true_label,
#             }
#             try:
#                 with st.spinner("Envoi en cours..."):
#                     fb_response = requests.post(f"{API_URL}/feedback", json=feedback_data, timeout=30)

#                 if fb_response.status_code == 200:
#                     fb_result = fb_response.json()
#                     st.markdown("""
#                     <div class="feedback-success">Feedback enregistre avec succes !</div>
#                     """, unsafe_allow_html=True)

#                     cols = st.columns(3)
#                     with cols[0]:
#                         st.metric("Total echantillons", fb_result.get("total_samples", "N/A"))
#                     if fb_result.get("retrained", False):
#                         with cols[1]:
#                             st.metric("Nouvelle Accuracy", f"{fb_result.get('new_accuracy', 0):.2%}")
#                         with cols[2]:
#                             st.metric("Nouveau F1-Score", f"{fb_result.get('new_f1_score', 0):.2%}")
#                         st.balloons()
#                         st.success("Le modele a ete re-entraine automatiquement !")
#                     else:
#                         with cols[1]:
#                             st.metric("Prochain re-entrainement", f"Dans {fb_result.get('next_retrain_at', '?')} feedbacks")
#                 else:
#                     st.error(f"Erreur : {fb_response.text}")
#             except Exception as e:
#                 st.error(f"Erreur : {str(e)}")


# # ─────────────────────────────────────
# # TAB 4 — A PROPOS
# # ─────────────────────────────────────
# with tab_about:

#     # ── Presentation du projet ──
#     st.markdown("""
#     <div class="med-card">
#         <h3>A propos de DiabetAI Pro</h3>
#         <p class="card-sub">Systeme MLOps complet de prediction du risque de diabete</p>
#         <p style="color:#334155; font-size:0.92rem; line-height:1.7; margin:12px 0 0 0;">
#             <strong>DiabetAI Pro</strong> est une application de prediction du risque de diabete
#             basee sur l'intelligence artificielle. Elle s'appuie sur le dataset
#             <strong>Pima Indians Diabetes</strong> (768 observations, 8 features medicales) pour
#             entrainer un modele de classification capable d'estimer la probabilite
#             qu'un patient soit atteint de diabete de type 2.<br><br>
#             Le projet integre une pipeline <strong>MLOps complete</strong> : entrainement automatise,
#             serving via API REST, interface utilisateur interactive, systeme de feedback
#             pour le re-entrainement continu, et monitoring des performances et du data drift
#             via <strong>Evidently AI</strong>.
#         </p>
#     </div>
#     """, unsafe_allow_html=True)

   

#     # ── Systeme de seuils ──
#     st.markdown("""
#     <div class="med-card">
#         <h3>Systeme de seuils de risque</h3>
#         <p class="card-sub">4 niveaux de gravite bases sur la probabilite retournee par le modele</p>
#         <table class="threshold-table">
#             <thead>
#                 <tr>
#                     <th>Niveau</th>
#                     <th>Probabilite</th>
#                     <th>Action</th>
#                     <th>Orientation</th>
#                 </tr>
#             </thead>
#             <tbody>
#                 <tr>
#                     <td><span class="level-dot" style="background:#10b981;"></span>Risque faible</td>
#                     <td><strong>0% &ndash; 29%</strong></td>
#                     <td>Encouragement et prevention</td>
#                     <td>Conseils de vie saine (alimentation, sport, sommeil)</td>
#                 </tr>
#                 <tr>
#                     <td><span class="level-dot" style="background:#0ea5e9;"></span>Risque modere faible</td>
#                     <td><strong>30% &ndash; 49%</strong></td>
#                     <td>Surveillance recommandee</td>
#                     <td>Ajustements du mode de vie, bilan sanguin annuel</td>
#                 </tr>
#                 <tr>
#                     <td><span class="level-dot" style="background:#f59e0b;"></span>Risque modere eleve</td>
#                     <td><strong>50% &ndash; 69%</strong></td>
#                     <td>Consultation medicale</td>
#                     <td>Lien Doctolib vers medecin generaliste pour bilan</td>
#                 </tr>
#                 <tr>
#                     <td><span class="level-dot" style="background:#ef4444;"></span>Risque eleve</td>
#                     <td><strong>70% &ndash; 100%</strong></td>
#                     <td>Urgence medicale</td>
#                     <td>Liens Doctolib endocrinologue + diabetologue, numeros d'urgence (SAMU, SOS Medecins)</td>
#                 </tr>
#             </tbody>
#         </table>
#         <div class="disclaimer-box">
#             <span class="disc-icon">\u26A0\uFE0F</span>
#             <span class="disc-text">
#                 Ces seuils sont definis a titre indicatif pour orienter l'utilisateur.
#                 Le modele fournit une <strong>estimation probabiliste</strong> et ne remplace en aucun cas un diagnostic medical.
#                 Seul un professionnel de sante est habilite a poser un diagnostic de diabete.
#             </span>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)



# # ═══════════════════════════════════════════
# # FOOTER
# # ═══════════════════════════════════════════
# st.markdown("""
# <div class="app-footer">
#     DiabetAI Pro v2.5 &mdash; Systeme MLOps complet<br>
#     Construit avec Streamlit, FastAPI & Plotly<br>
#     <span style="color:#94a3b8;">Cet outil est une aide a la decision. Consultez toujours un professionnel de sante.</span>
# </div>
# """, unsafe_allow_html=True)

import streamlit as st
import requests
import plotly.graph_objects as go
from datetime import datetime

# ═══════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════
st.set_page_config(
    page_title="DiabetAI Pro",
    page_icon="https://em-content.zobj.net/source/apple/391/hospital_1f3e5.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

API_URL = "http://serving-api:8080"

# ═══════════════════════════════════════════
# CSS — DESIGN MEDICAL MODERNE
# ═══════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; }

.stApp {
    background: #f0f4f8;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

section[data-testid="stSidebar"] { display: none; }
#MainMenu, footer, header { visibility: hidden; }

/* ── Streamlit overrides ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0;
    background: white;
    border-radius: 16px;
    padding: 6px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    margin-bottom: 1.5rem;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 12px;
    padding: 12px 28px;
    font-weight: 600;
    font-size: 0.9rem;
    color: #64748b;
    background: transparent;
    border: none;
    transition: all 0.25s ease;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
    color: white !important;
    box-shadow: 0 4px 12px rgba(14,165,233,0.35);
}
.stTabs [data-baseweb="tab-panel"] { padding: 0; }
.stTabs [data-baseweb="tab-highlight"] { display: none; }
.stTabs [data-baseweb="tab-border"] { display: none; }

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 14px 32px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    letter-spacing: 0.02em;
    box-shadow: 0 4px 16px rgba(14,165,233,0.35);
    transition: all 0.3s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(14,165,233,0.45) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* Number inputs */
.stNumberInput > div > div > input,
.stTextInput > div > div > input {
    border-radius: 12px !important;
    border: 2px solid #e2e8f0 !important;
    padding: 10px 14px !important;
    font-size: 0.95rem !important;
    transition: border-color 0.2s ease !important;
}
.stNumberInput > div > div > input:focus,
.stTextInput > div > div > input:focus {
    border-color: #0ea5e9 !important;
    box-shadow: 0 0 0 3px rgba(14,165,233,0.12) !important;
}

/* Slider */
.stSlider [data-baseweb="slider"] [role="slider"] {
    background: #0ea5e9 !important;
    border: 3px solid white !important;
    box-shadow: 0 2px 8px rgba(14,165,233,0.4) !important;
}

/* Select / Radio */
.stRadio > div { gap: 12px; }
.stRadio label {
    background: white;
    border: 2px solid #e2e8f0;
    border-radius: 12px;
    padding: 10px 18px !important;
    transition: all 0.2s ease;
}

/* ── Custom classes ── */
.hero {
    background: linear-gradient(135deg, #0c4a6e 0%, #0369a1 40%, #0ea5e9 100%);
    border-radius: 24px;
    padding: 2.5rem 2rem;
    margin-bottom: 2rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(12,74,110,0.3);
}
.hero::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle at 30% 70%, rgba(255,255,255,0.08) 0%, transparent 60%),
                radial-gradient(circle at 80% 20%, rgba(255,255,255,0.05) 0%, transparent 40%);
    pointer-events: none;
}
.hero h1 {
    font-size: 2.6rem;
    font-weight: 800;
    color: white;
    margin: 0 0 8px 0;
    letter-spacing: -0.03em;
    position: relative;
}
.hero p {
    color: rgba(255,255,255,0.8);
    font-size: 1.05rem;
    margin: 0;
    font-weight: 400;
    position: relative;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 50px;
    padding: 6px 16px;
    font-size: 0.8rem;
    color: rgba(255,255,255,0.95);
    font-weight: 500;
    margin-bottom: 16px;
    position: relative;
}

/* Cards */
.med-card {
    background: white;
    border-radius: 20px;
    padding: 1.8rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
    margin-bottom: 1rem;
    border: 1px solid rgba(226,232,240,0.8);
    transition: box-shadow 0.3s ease;
}
.med-card:hover {
    box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 8px 32px rgba(0,0,0,0.08);
}
.med-card h3 {
    margin: 0 0 6px 0;
    font-size: 1.15rem;
    font-weight: 700;
    color: #0c4a6e;
}
.med-card .card-sub {
    color: #94a3b8;
    font-size: 0.85rem;
    margin: 0 0 20px 0;
}

/* Health badges */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 12px;
    border-radius: 50px;
    font-weight: 600;
    font-size: 0.78rem;
    letter-spacing: 0.01em;
}
.badge-ok { background: #dcfce7; color: #166534; }
.badge-warn { background: #fef3c7; color: #92400e; }
.badge-bad { background: #fee2e2; color: #991b1b; }

/* Results — 4 niveaux */
.result-card {
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    animation: resultIn 0.5s ease;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: -40%;
    right: -20%;
    width: 200px;
    height: 200px;
    background: rgba(255,255,255,0.08);
    border-radius: 50%;
    pointer-events: none;
}
.result-card h2 {
    margin: 0 0 4px 0;
    font-size: 1.8rem;
    font-weight: 800;
    position: relative;
}
.result-card p {
    margin: 0;
    opacity: 0.9;
    font-size: 0.95rem;
    position: relative;
}
.result-card .result-emoji {
    font-size: 2.5rem;
    margin-bottom: 10px;
    display: block;
    position: relative;
}

.result-safe {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    color: white;
    box-shadow: 0 12px 40px rgba(16,185,129,0.3);
}
.result-low {
    background: linear-gradient(135deg, #0ea5e9 0%, #0284c7 100%);
    color: white;
    box-shadow: 0 12px 40px rgba(14,165,233,0.3);
}
.result-moderate {
    background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
    color: white;
    box-shadow: 0 12px 40px rgba(245,158,11,0.3);
}
.result-high {
    background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%);
    color: white;
    box-shadow: 0 12px 40px rgba(239,68,68,0.3);
}

/* Encouragement card */
.encourage-card {
    background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
    border: 2px solid #6ee7b7;
    border-radius: 20px;
    padding: 1.8rem;
    margin: 1rem 0;
}
.encourage-card h4 {
    color: #065f46;
    margin: 0 0 10px 0;
    font-size: 1.1rem;
    font-weight: 700;
}
.encourage-card p {
    color: #047857;
    margin: 0 0 6px 0;
    font-size: 0.92rem;
    line-height: 1.7;
}
.encourage-card .tips-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 14px;
}
.encourage-card .tip-item {
    background: rgba(255,255,255,0.7);
    border-radius: 12px;
    padding: 12px 14px;
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 0.88rem;
    color: #065f46;
    font-weight: 500;
}
.encourage-card .tip-icon {
    font-size: 1.2rem;
    flex-shrink: 0;
}

/* Warning moderate */
.alert-moderate {
    background: #fffbeb;
    border: 2px solid #fde68a;
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
}
.alert-moderate h4 {
    color: #92400e;
    margin: 0 0 8px 0;
    font-size: 1.05rem;
}
.alert-moderate p {
    color: #78350f;
    margin: 0 0 12px 0;
    font-size: 0.9rem;
    line-height: 1.6;
}
.alert-moderate .btn-moderate {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #f59e0b;
    color: white !important;
    text-decoration: none;
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: 700;
    font-size: 0.9rem;
    transition: all 0.2s ease;
    box-shadow: 0 4px 12px rgba(245,158,11,0.3);
}
.alert-moderate .btn-moderate:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(245,158,11,0.4);
}

/* Severity bar */
.severity-bar {
    display: flex;
    gap: 4px;
    margin: 16px 0 8px 0;
    height: 8px;
    border-radius: 8px;
    overflow: hidden;
}
.severity-bar .seg {
    flex: 1;
    border-radius: 4px;
    transition: opacity 0.3s ease;
}
.severity-bar .seg-green { background: #10b981; }
.severity-bar .seg-blue { background: #0ea5e9; }
.severity-bar .seg-orange { background: #f59e0b; }
.severity-bar .seg-red { background: #ef4444; }
.severity-labels {
    display: flex;
    justify-content: space-between;
    font-size: 0.7rem;
    color: #94a3b8;
    font-weight: 500;
    margin-bottom: 12px;
}

/* Metric cards */
.metric-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 1rem 0;
}
.metric-card {
    background: white;
    border-radius: 16px;
    padding: 1.2rem;
    text-align: center;
    border: 1px solid #e2e8f0;
}
.metric-card .metric-label {
    font-size: 0.78rem;
    color: #94a3b8;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
}
.metric-card .metric-value {
    font-size: 1.6rem;
    font-weight: 800;
    color: #0c4a6e;
}
.metric-card .metric-sub {
    font-size: 0.75rem;
    color: #94a3b8;
    margin-top: 2px;
}

/* Alert card */
.alert-urgent {
    background: #fef2f2;
    border: 2px solid #fecaca;
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
}
.alert-urgent h4 {
    color: #991b1b;
    margin: 0 0 8px 0;
    font-size: 1.05rem;
}
.alert-urgent p {
    color: #7f1d1d;
    margin: 0 0 12px 0;
    font-size: 0.9rem;
    line-height: 1.6;
}
.alert-urgent .btn-urgent {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #ef4444;
    color: white !important;
    text-decoration: none;
    border-radius: 12px;
    padding: 10px 20px;
    font-weight: 700;
    font-size: 0.9rem;
    transition: all 0.2s ease;
    box-shadow: 0 4px 12px rgba(239,68,68,0.3);
}
.alert-urgent .btn-urgent:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 16px rgba(239,68,68,0.4);
}
.contact-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin: 12px 0;
}
.contact-item {
    background: white;
    border: 1px solid #fecaca;
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 0.85rem;
    color: #991b1b;
    font-weight: 500;
}

/* Recommendation */
.reco-item {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    background: #f0f9ff;
    border-left: 4px solid #0ea5e9;
    border-radius: 0 12px 12px 0;
    padding: 14px 16px;
    margin-bottom: 10px;
}
.reco-item .reco-icon {
    font-size: 1.3rem;
    flex-shrink: 0;
    margin-top: 2px;
}
.reco-item .reco-text {
    font-size: 0.9rem;
    color: #0c4a6e;
    line-height: 1.5;
}
.reco-item .reco-text strong { color: #0369a1; }

/* History */
.history-item {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 14px 18px;
    border-bottom: 1px solid #f1f5f9;
    transition: background 0.2s ease;
}
.history-item:last-child { border-bottom: none; }
.history-item:hover { background: #f8fafc; }
.history-dot {
    width: 10px;
    height: 10px;
    border-radius: 50%;
    flex-shrink: 0;
}
.history-dot.safe { background: #10b981; box-shadow: 0 0 8px rgba(16,185,129,0.4); }
.history-dot.danger { background: #ef4444; box-shadow: 0 0 8px rgba(239,68,68,0.4); }
.history-info { flex: 1; }
.history-info .history-time {
    font-size: 0.8rem;
    color: #94a3b8;
    font-weight: 500;
}
.history-info .history-status {
    font-size: 0.92rem;
    font-weight: 600;
    color: #1e293b;
}
.history-info .history-detail {
    font-size: 0.8rem;
    color: #94a3b8;
}

/* Feedback */
.feedback-success {
    background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
    border: 1px solid #a7f3d0;
    border-radius: 14px;
    padding: 1.2rem;
    text-align: center;
    color: #065f46;
    font-weight: 600;
}

/* Footer */
.app-footer {
    text-align: center;
    padding: 2rem 0 1rem 0;
    color: #94a3b8;
    font-size: 0.8rem;
    line-height: 1.8;
}
.app-footer a { color: #0ea5e9; text-decoration: none; }

/* Info grid */
.info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin: 16px 0;
}
.info-item {
    background: #f0f9ff;
    border-radius: 12px;
    padding: 14px;
    border: 1px solid #e0f2fe;
}
.info-item .info-label {
    font-size: 0.75rem;
    color: #0369a1;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
}
.info-item .info-val {
    font-size: 0.9rem;
    color: #0c4a6e;
    font-weight: 500;
}

/* About — Architecture */
.archi-flow {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0;
    flex-wrap: wrap;
    margin: 20px 0 12px 0;
}
.archi-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
    padding: 14px 18px;
    background: #f0f9ff;
    border-radius: 14px;
    border: 1px solid #e0f2fe;
    min-width: 110px;
    text-align: center;
    transition: transform 0.2s ease;
}
.archi-step:hover { transform: translateY(-2px); }
.archi-step .archi-icon { font-size: 1.6rem; }
.archi-step .archi-name {
    font-size: 0.82rem;
    font-weight: 700;
    color: #0c4a6e;
}
.archi-step .archi-desc {
    font-size: 0.7rem;
    color: #64748b;
    line-height: 1.3;
}
.archi-arrow {
    font-size: 1.3rem;
    color: #94a3b8;
    padding: 0 4px;
    flex-shrink: 0;
}

/* Threshold table */
.threshold-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    border-radius: 14px;
    overflow: hidden;
    margin: 16px 0;
    font-size: 0.88rem;
}
.threshold-table th {
    background: #0c4a6e;
    color: white;
    font-weight: 600;
    padding: 12px 16px;
    text-align: left;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
}
.threshold-table td {
    padding: 12px 16px;
    border-bottom: 1px solid #f1f5f9;
    color: #334155;
}
.threshold-table tr:last-child td { border-bottom: none; }
.threshold-table tr:nth-child(even) td { background: #f8fafc; }
.threshold-table .level-dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 8px;
    vertical-align: middle;
}

/* Team grid */
.team-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 12px;
    margin: 16px 0;
}
.team-item {
    background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
    border-radius: 14px;
    padding: 16px;
    text-align: center;
    border: 1px solid #bae6fd;
}
.team-item .team-avatar {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: #0ea5e9;
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 1.1rem;
    margin: 0 auto 10px auto;
}
.team-item .team-name {
    font-weight: 700;
    color: #0c4a6e;
    font-size: 0.9rem;
}
.team-item .team-role {
    font-size: 0.78rem;
    color: #64748b;
    margin-top: 2px;
}

/* Disclaimer */
.disclaimer-box {
    background: #fffbeb;
    border: 1px solid #fde68a;
    border-radius: 14px;
    padding: 16px 20px;
    margin: 16px 0;
    display: flex;
    align-items: flex-start;
    gap: 12px;
}
.disclaimer-box .disc-icon { font-size: 1.3rem; flex-shrink: 0; margin-top: 2px; }
.disclaimer-box .disc-text { font-size: 0.88rem; color: #78350f; line-height: 1.6; }

/* Animations */
@keyframes resultIn {
    from { opacity: 0; transform: translateY(16px) scale(0.98); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════
# FONCTIONS UTILITAIRES
# ═══════════════════════════════════════════
def health_badge(value, param):
    """Retourne le HTML d'un badge de sante."""
    thresholds = {
        "Glucose":       {"ok": (70, 140),   "warn": (140, 180)},
        "BloodPressure": {"ok": (60, 90),    "warn": (90, 110)},
        "BMI":           {"ok": (18.5, 25),  "warn": (25, 30)},
        "Insulin":       {"ok": (16, 166),   "warn": (166, 300)},
        "Age":           {"ok": (0, 45),     "warn": (45, 60)},
    }
    if param not in thresholds:
        return ""
    t = thresholds[param]
    if t["ok"][0] <= value <= t["ok"][1]:
        return '<span class="badge badge-ok">Normal</span>'
    if t["warn"][0] < value <= t["warn"][1]:
        return '<span class="badge badge-warn">Attention</span>'
    return '<span class="badge badge-bad">Critique</span>'


def get_recommendations(data, prediction, probability=0.0):
    """Genere des recommandations personnalisees basees sur les valeurs et le seuil."""
    recs = []
    pct = probability * 100

    if data["Glucose"] > 140:
        recs.append(("drop", "<strong>Glucose eleve</strong> : Reduisez les sucres raffines, privilegiez les fibres et consultez votre medecin pour un suivi glycemique."))
    if data["BMI"] > 30:
        recs.append(("heart", "<strong>IMC eleve</strong> : Adoptez une alimentation equilibree et une activite physique reguliere (30 min/jour minimum)."))
    elif data["BMI"] > 25:
        recs.append(("scale", "<strong>Surpoids</strong> : Attention a l'equilibre alimentaire. Favorisez les legumes, les proteines maigres et l'hydratation."))
    if data["BloodPressure"] > 90:
        recs.append(("activity", "<strong>Tension elevee</strong> : Reduisez le sel, gerez le stress et consultez votre medecin traitant."))
    if data["Insulin"] > 200:
        recs.append(("syringe", "<strong>Insuline elevee</strong> : Consultez un endocrinologue pour evaluation approfondie."))
    if data["Age"] > 45 and pct >= 30:
        recs.append(("calendar", "<strong>Facteur d'age</strong> : Apres 45 ans le risque augmente, un suivi medical annuel est recommande."))

    # Threshold-specific recommendations
    if pct >= 70:
        recs.append(("syringe", "<strong>Urgence medicale</strong> : Prenez rendez-vous avec un endocrinologue ou diabetologue le plus tot possible via <a href='https://www.doctolib.fr/endocrinologue' target='_blank' style='color:#0369a1;text-decoration:underline;'>Doctolib</a>."))
    elif pct >= 50:
        recs.append(("calendar", "<strong>Bilan recommande</strong> : Planifiez une consultation chez votre medecin traitant dans les 2 semaines pour un bilan glycemique complet."))
    elif pct >= 30:
        recs.append(("check", "<strong>Surveillance</strong> : Effectuez un controle glycemique lors de votre prochaine visite chez le medecin."))

    if not recs:
        recs.append(("check", "<strong>Tout est en ordre</strong> : Vos parametres sont excellents. Continuez votre mode de vie sain, gardez une alimentation equilibree et restez actif !"))
    return recs


RECO_ICONS = {
    "drop": "\U0001FA78",
    "heart": "\u2764\ufe0f",
    "scale": "\u2696\ufe0f",
    "activity": "\U0001F4C8",
    "syringe": "\U0001F489",
    "calendar": "\U0001F4C5",
    "check": "\u2705",
}


def build_gauge(probability):
    """Construit la jauge de risque Plotly."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability * 100,
        number={"suffix": "%", "font": {"size": 42, "color": "#0c4a6e", "family": "Inter"}},
        domain={"x": [0, 1], "y": [0, 1]},
        gauge={
            "axis": {"range": [0, 100], "tickwidth": 0, "tickcolor": "rgba(0,0,0,0)"},
            "bar": {"color": "#0ea5e9", "thickness": 0.3},
            "bgcolor": "#f1f5f9",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 30], "color": "#dcfce7"},
                {"range": [30, 60], "color": "#fef3c7"},
                {"range": [60, 100], "color": "#fee2e2"},
            ],
            "threshold": {
                "line": {"color": "#ef4444", "width": 3},
                "thickness": 0.8,
                "value": probability * 100,
            },
        },
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter"},
        height=260,
        margin=dict(t=30, b=10, l=30, r=30),
    )
    return fig


def build_radar(data):
    """Construit le radar de comparaison patient vs normales."""
    labels = ["Glucose", "Tension", "IMC", "Insuline", "Age"]
    maxes = [300, 200, 70, 1000, 120]
    patient_vals = [
        data["Glucose"],
        data["BloodPressure"],
        data["BMI"],
        data["Insulin"],
        data["Age"],
    ]
    normal_vals = [105, 75, 22, 90, 35]

    patient_norm = [(v / m) * 100 for v, m in zip(patient_vals, maxes)]
    normal_norm = [(v / m) * 100 for v, m in zip(normal_vals, maxes)]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=patient_norm + [patient_norm[0]],
        theta=labels + [labels[0]],
        fill="toself",
        name="Patient",
        fillcolor="rgba(14,165,233,0.15)",
        line=dict(color="#0ea5e9", width=2.5),
    ))
    fig.add_trace(go.Scatterpolar(
        r=normal_norm + [normal_norm[0]],
        theta=labels + [labels[0]],
        fill="toself",
        name="Normales",
        fillcolor="rgba(16,185,129,0.1)",
        line=dict(color="#10b981", width=2, dash="dot"),
    ))
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, range=[0, 100], showticklabels=False, gridcolor="#e2e8f0"),
            angularaxis=dict(gridcolor="#e2e8f0", linecolor="#e2e8f0"),
        ),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.15,
            xanchor="center",
            x=0.5,
            font=dict(size=12),
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter", "color": "#334155"},
        height=380,
        margin=dict(t=40, b=60, l=60, r=60),
    )
    return fig


# ═══════════════════════════════════════════
# SESSION STATE
# ═══════════════════════════════════════════
if "history" not in st.session_state:
    st.session_state["history"] = []

# ═══════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════
st.markdown("""
<div class="hero">
    <div class="hero-badge">IA Medicale &middot; v2.5</div>
    <h1>DiabetAI Pro</h1>
    <p>Systeme de prediction intelligent du risque de diabete</p>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════
# API STATUS (discret)
# ═══════════════════════════════════════════
try:
    _health = requests.get(f"{API_URL}/health", timeout=2)
    api_ok = _health.status_code == 200
except Exception:
    api_ok = False


# ═══════════════════════════════════════════
# ONGLETS
# ═══════════════════════════════════════════
tab_analyse, tab_history, tab_feedback, tab_about = st.tabs([
    "Analyse",
    "Historique",
    "Feedback",
    "A propos",
])


# ─────────────────────────────────────
# TAB 1 — ANALYSE PATIENT
# ─────────────────────────────────────
with tab_analyse:

    # -- Formulaire --
    st.markdown("""
    <div class="med-card">
        <h3>Donnees du patient</h3>
        <p class="card-sub">Renseignez les informations et parametres cliniques pour obtenir une analyse</p>
    </div>
    """, unsafe_allow_html=True)

    # -- Identification du patient --
    st.markdown("""
    <div class="med-card">
        <h3>Identification du patient</h3>
        <p class="card-sub">Nom et prenom pour associer l'analyse a un patient</p>
    </div>
    """, unsafe_allow_html=True)

    col_id_left, col_id_right = st.columns(2, gap="large")
    with col_id_left:
        patient_nom = st.text_input(
            "Nom de famille",
            value="",
            placeholder="Ex: Dupont",
            help="Nom de famille du patient",
        )
    with col_id_right:
        patient_prenom = st.text_input(
            "Prenom",
            value="",
            placeholder="Ex: Jean",
            help="Prenom du patient",
        )

    col_left, col_right = st.columns(2, gap="large")

    with col_left:
        st.markdown("##### Donnees cliniques")

        pregnancies = st.number_input(
            "Nombre de grossesses",
            min_value=0, max_value=20, value=1, step=1,
            help="Nombre de fois enceinte",
        )

        glucose = st.number_input(
            "Glucose (mg/dL)",
            min_value=0, max_value=300, value=120, step=1,
            help="Concentration de glucose plasmatique a jeun",
        )
        st.markdown(health_badge(glucose, "Glucose"), unsafe_allow_html=True)

        blood_pressure = st.number_input(
            "Pression arterielle (mm Hg)",
            min_value=0, max_value=200, value=70, step=1,
            help="Pression arterielle diastolique",
        )
        st.markdown(health_badge(blood_pressure, "BloodPressure"), unsafe_allow_html=True)

        skin_thickness = st.number_input(
            "Epaisseur de la peau (mm)",
            min_value=0, max_value=100, value=20, step=1,
            help="Epaisseur du pli cutane du triceps",
        )

    with col_right:
        st.markdown("##### Donnees biometriques")

        insulin = st.number_input(
            "Insuline (uU/mL)",
            min_value=0, max_value=1000, value=80, step=1,
            help="Insuline serique 2h apres glucose",
        )
        st.markdown(health_badge(insulin, "Insulin"), unsafe_allow_html=True)

        bmi = st.number_input(
            "IMC (kg/m2)",
            min_value=0.0, max_value=70.0, value=25.0, step=0.1,
            help="Indice de masse corporelle",
        )
        st.markdown(health_badge(bmi, "BMI"), unsafe_allow_html=True)

        dpf = st.slider(
            "Score genetique (DPF)",
            min_value=0.000, max_value=3.000, value=0.500, step=0.001,
            format="%.3f",
            help="Fonction de pedigree du diabete (0 - 3)",
        )

        age = st.number_input(
            "Age (annees)",
            min_value=1, max_value=120, value=30, step=1,
        )
        st.markdown(health_badge(age, "Age"), unsafe_allow_html=True)

    # -- Bouton analyse --
    st.markdown("")
    predict_btn = st.button("ANALYSER LE RISQUE", use_container_width=True, type="primary")

    # -- Traitement --
    if predict_btn:
        # Validation du nom et prenom
        if not patient_nom.strip() or not patient_prenom.strip():
            st.warning("Veuillez renseigner le nom et le prenom du patient avant de lancer l'analyse.")
            st.stop()

        patient_full_name = f"{patient_prenom.strip()} {patient_nom.strip()}"

        input_data = {
            "Pregnancies": float(pregnancies),
            "Glucose": float(glucose),
            "BloodPressure": float(blood_pressure),
            "SkinThickness": float(skin_thickness),
            "Insulin": float(insulin),
            "BMI": float(bmi),
            "DiabetesPedigreeFunction": float(dpf),
            "Age": float(age),
        }

        if not api_ok:
            st.error("L'API n'est pas disponible. Verifiez que le conteneur serving-api est demarre.")
            st.stop()

        try:
            with st.spinner("Analyse en cours..."):
                response = requests.post(f"{API_URL}/predict", json=input_data, timeout=10)

            if response.status_code != 200:
                st.error(f"Erreur de l'API : {response.text}")
                st.stop()

            result = response.json()
            prediction = result["prediction"]
            probability = result["probability"]

            # ── Determine severity level based on probability thresholds ──
            pct = probability * 100
            if pct < 30:
                level = "safe"
                level_label = "Risque faible"
                level_emoji = "\u2705"
                level_msg = "Excellente nouvelle ! Vos parametres sont dans les normes."
                level_css = "result-safe"
                level_verdict = "Sain"
            elif pct < 50:
                level = "low"
                level_label = "Risque modere faible"
                level_emoji = "\U0001F6C8"
                level_msg = "Quelques parametres meritent votre attention. Restez vigilant."
                level_css = "result-low"
                level_verdict = "A surveiller"
            elif pct < 70:
                level = "moderate"
                level_label = "Risque modere eleve"
                level_emoji = "\u26A0\uFE0F"
                level_msg = "Plusieurs indicateurs sont preoccupants. Consultez un medecin."
                level_css = "result-moderate"
                level_verdict = "Consultation recommandee"
            else:
                level = "high"
                level_label = "Risque eleve"
                level_emoji = "\U0001F6A8"
                level_msg = "Risque important detecte. Consultez un professionnel rapidement."
                level_css = "result-high"
                level_verdict = "Urgent"

            # Save in session
            st.session_state["last_result"] = result
            st.session_state["last_input"] = input_data
            st.session_state["last_patient_name"] = patient_full_name
            st.session_state["history"].append({
                "time": datetime.now().strftime("%d/%m %H:%M"),
                "patient_name": patient_full_name,
                "patient_nom": patient_nom.strip(),
                "patient_prenom": patient_prenom.strip(),
                "prediction": prediction,
                "probability": probability,
                "level": level,
                "level_label": level_label,
                "glucose": glucose,
                "bmi": bmi,
                "age": age,
            })

            # ── Result card ──
            st.markdown("")
            st.markdown(f"""
            <div class="result-card {level_css}">
                <span class="result-emoji">{level_emoji}</span>
                <p style="margin:0 0 6px 0; font-size:0.85rem; opacity:0.85; text-transform:uppercase; letter-spacing:0.05em; font-weight:600;">Patient : {patient_full_name}</p>
                <h2>{level_label}</h2>
                <p>{level_msg}</p>
                <p style="margin-top:10px; font-size:1.4rem; font-weight:800;">{probability:.1%}</p>
            </div>
            """, unsafe_allow_html=True)

            # ── Severity bar ──
            opacities = {"safe": [1, 0.25, 0.25, 0.25], "low": [1, 1, 0.25, 0.25], "moderate": [1, 1, 1, 0.25], "high": [1, 1, 1, 1]}
            ops = opacities[level]
            st.markdown(f"""
            <div class="severity-bar">
                <div class="seg seg-green" style="opacity:{ops[0]}"></div>
                <div class="seg seg-blue" style="opacity:{ops[1]}"></div>
                <div class="seg seg-orange" style="opacity:{ops[2]}"></div>
                <div class="seg seg-red" style="opacity:{ops[3]}"></div>
            </div>
            <div class="severity-labels">
                <span>0% - Sain</span>
                <span>30%</span>
                <span>50%</span>
                <span>70%</span>
                <span>100% - Critique</span>
            </div>
            """, unsafe_allow_html=True)

            # ── Metrics row ──
            confidence = "Elevee" if probability > 0.8 or probability < 0.2 else ("Moyenne" if probability > 0.6 or probability < 0.4 else "Faible")
            st.markdown(f"""
            <div class="metric-row" style="grid-template-columns: repeat(4, 1fr);">
                <div class="metric-card">
                    <div class="metric-label">Patient</div>
                    <div class="metric-value" style="font-size:1.1rem;">{patient_full_name}</div>
                    <div class="metric-sub">Analyse individuelle</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Probabilite</div>
                    <div class="metric-value">{probability:.1%}</div>
                    <div class="metric-sub">Score du modele</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Verdict</div>
                    <div class="metric-value">{level_verdict}</div>
                    <div class="metric-sub">{level_label}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Confiance</div>
                    <div class="metric-value">{confidence}</div>
                    <div class="metric-sub">Niveau de certitude</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # ── Gauge + Radar ──
            col_g, col_r = st.columns(2)
            with col_g:
                st.markdown('<div class="med-card"><h3>Jauge de risque</h3>', unsafe_allow_html=True)
                st.plotly_chart(build_gauge(probability), use_container_width=True, config={"displayModeBar": False})
                st.markdown("</div>", unsafe_allow_html=True)
            with col_r:
                st.markdown('<div class="med-card"><h3>Profil vs Normales</h3>', unsafe_allow_html=True)
                st.plotly_chart(build_radar(input_data), use_container_width=True, config={"displayModeBar": False})
                st.markdown("</div>", unsafe_allow_html=True)

            # ── Recommendations ──
            recs = get_recommendations(input_data, prediction, probability)
            st.markdown('<div class="med-card"><h3>Recommandations personnalisees</h3><p class="card-sub">Basees sur vos resultats</p>', unsafe_allow_html=True)
            for icon_key, text in recs:
                icon = RECO_ICONS.get(icon_key, "")
                st.markdown(f"""
                <div class="reco-item">
                    <span class="reco-icon">{icon}</span>
                    <span class="reco-text">{text}</span>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

            # ── Level-based response ──
            if level == "safe":
                st.markdown("""
                <div class="encourage-card">
                    <h4>Felicitations, continuez comme ca !</h4>
                    <p>
                        Vos indicateurs de sante sont bons. Maintenez vos bonnes habitudes
                        pour rester en forme et prevenir tout risque futur.
                    </p>
                    <div class="tips-grid">
                        <div class="tip-item">
                            <span class="tip-icon">\U0001F966</span>
                            <span>5 fruits et legumes par jour</span>
                        </div>
                        <div class="tip-item">
                            <span class="tip-icon">\U0001F3C3</span>
                            <span>30 min d'activite physique / jour</span>
                        </div>
                        <div class="tip-item">
                            <span class="tip-icon">\U0001F4A7</span>
                            <span>1.5L d'eau par jour minimum</span>
                        </div>
                        <div class="tip-item">
                            <span class="tip-icon">\U0001F634</span>
                            <span>7 a 9h de sommeil par nuit</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            elif level == "low":
                st.markdown("""
                <div class="encourage-card" style="background: linear-gradient(135deg, #eff6ff, #dbeafe); border-color: #93c5fd;">
                    <h4 style="color: #1e40af;">Restez vigilant, quelques points a surveiller</h4>
                    <p style="color: #1e3a5f;">
                        Vos resultats sont globalement corrects, mais certains parametres
                        commencent a se rapprocher des seuils limites. Quelques ajustements
                        dans votre mode de vie peuvent faire toute la difference.
                    </p>
                    <div class="tips-grid">
                        <div class="tip-item" style="color: #1e40af;">
                            <span class="tip-icon">\U0001F957</span>
                            <span>Reduisez les sucres raffines</span>
                        </div>
                        <div class="tip-item" style="color: #1e40af;">
                            <span class="tip-icon">\U0001FA7A</span>
                            <span>Bilan sanguin annuel recommande</span>
                        </div>
                        <div class="tip-item" style="color: #1e40af;">
                            <span class="tip-icon">\u2696\uFE0F</span>
                            <span>Surveillez votre poids regulierement</span>
                        </div>
                        <div class="tip-item" style="color: #1e40af;">
                            <span class="tip-icon">\U0001F9D8</span>
                            <span>Gerez votre stress au quotidien</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            elif level == "moderate":
                st.markdown("""
                <div class="alert-moderate">
                    <h4>\u26A0\uFE0F Consultation medicale recommandee</h4>
                    <p>
                        Plusieurs de vos indicateurs depassent les seuils normaux. Nous vous
                        recommandons de consulter votre medecin traitant pour un bilan complet.
                        Un diagnostic precoce permet une prise en charge efficace.
                    </p>
                    <div class="contact-grid">
                        <div class="contact-item" style="border-color: #fde68a; color: #92400e;">Medecin traitant &mdash; En priorite</div>
                        <div class="contact-item" style="border-color: #fde68a; color: #92400e;">Pharmacie &mdash; Conseil de depistage</div>
                    </div>
                    <a href="https://www.doctolib.fr/medecin-generaliste" target="_blank" class="btn-moderate">
                        Prendre RDV Medecin &rarr; Doctolib
                    </a>
                </div>
                """, unsafe_allow_html=True)

            else:  # high
                st.markdown("""
                <div class="alert-urgent">
                    <h4>\U0001F6A8 Action medicale urgente recommandee</h4>
                    <p>
                        Le systeme a detecte un risque eleve de diabete. Il est fortement
                        recommande de consulter un specialiste (endocrinologue ou diabetologue)
                        dans les meilleurs delais pour un diagnostic complet et une prise en charge adaptee.
                    </p>
                    <div class="contact-grid">
                        <div class="contact-item">SOS Medecins &mdash; 3624</div>
                        <div class="contact-item">SAMU &mdash; 15</div>
                        <div class="contact-item">Pharmacie de garde &mdash; 3237</div>
                        <div class="contact-item">Medecin traitant</div>
                    </div>
                    <a href="https://www.doctolib.fr/endocrinologue" target="_blank" class="btn-urgent">
                        RDV Endocrinologue &rarr; Doctolib
                    </a>
                    &nbsp;&nbsp;
                    <a href="https://www.doctolib.fr/diabetologue" target="_blank" class="btn-urgent" style="background:#b91c1c;">
                        RDV Diabetologue &rarr; Doctolib
                    </a>
                    &nbsp;&nbsp;
                    <a href="https://www.ameli.fr/assure/sante/urgence/numeros-urgence" target="_blank" class="btn-urgent" style="background:#0ea5e9; box-shadow: 0 4px 12px rgba(14,165,233,0.3);">
                        Numeros d'urgence
                    </a>
                </div>
                """, unsafe_allow_html=True)

            # ── Technical details ──
            with st.expander("Voir les details techniques (JSON)"):
                st.json(result)

        except requests.exceptions.ConnectionError:
            st.error("Impossible de contacter l'API. Verifiez que le conteneur est en cours d'execution.")
        except Exception as e:
            st.error(f"Erreur inattendue : {str(e)}")


# ─────────────────────────────────────
# TAB 2 — HISTORIQUE
# ─────────────────────────────────────
with tab_history:
    st.markdown("""
    <div class="med-card">
        <h3>Historique des analyses</h3>
        <p class="card-sub">Vos 10 dernieres analyses sont conservees dans la session</p>
    </div>
    """, unsafe_allow_html=True)

    history = st.session_state.get("history", [])

    if not history:
        st.info("Aucune analyse effectuee pour le moment. Rendez-vous dans l'onglet Analyse.")
    else:
        LEVEL_DOTS = {"safe": "#10b981", "low": "#0ea5e9", "moderate": "#f59e0b", "high": "#ef4444"}
        st.markdown('<div class="med-card" style="padding: 8px 0;">', unsafe_allow_html=True)
        for entry in reversed(history[-10:]):
            lvl = entry.get("level", "safe" if entry["prediction"] == 0 else "high")
            lvl_label = entry.get("level_label", "Risque eleve" if entry["prediction"] == 1 else "Risque faible")
            dot_color = LEVEL_DOTS.get(lvl, "#94a3b8")
            st.markdown(f"""
            <div class="history-item">
                <div class="history-dot" style="background:{dot_color}; box-shadow: 0 0 8px {dot_color}66;"></div>
                <div class="history-info">
                    <div class="history-status" style="font-size:0.95rem;">{entry.get("patient_name", "Patient inconnu")}</div>
                    <div class="history-detail" style="margin-top:2px;">{lvl_label} &mdash; {entry["probability"]:.1%}</div>
                    <div class="history-detail">Glucose: {entry["glucose"]} &middot; IMC: {entry["bmi"]} &middot; Age: {entry["age"]}</div>
                </div>
                <div class="history-time">{entry["time"]}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("Effacer l'historique"):
            st.session_state["history"] = []
            st.rerun()


# ─────────────────────────────────────
# TAB 3 — FEEDBACK
# ─────────────────────────────────────
with tab_feedback:
    st.markdown("""
    <div class="med-card">
        <h3>Ameliorer le modele</h3>
        <p class="card-sub">Si vous connaissez le diagnostic reel, aidez-nous a ameliorer la precision du modele en envoyant un feedback.</p>
    </div>
    """, unsafe_allow_html=True)

    if "last_result" not in st.session_state:
        st.info("Effectuez d'abord une analyse dans l'onglet Analyse pour pouvoir envoyer un feedback.")
    else:
        last_pred = st.session_state["last_result"]["prediction"]
        last_patient = st.session_state.get("last_patient_name", "Patient inconnu")
        st.markdown(f"""
        <div class="med-card">
            <p style="margin:0; color:#64748b; font-size:0.9rem;">
                Patient : <strong style="color:#0c4a6e;">{last_patient}</strong><br>
                Derniere prediction du modele : <strong style="color:#0c4a6e;">{"Diabete" if last_pred == 1 else "Sain"}</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)

        true_label = st.radio(
            "Quel est le diagnostic reel confirme ?",
            options=[0, 1],
            format_func=lambda x: "Pas de diabete" if x == 0 else "Diabete confirme",
            horizontal=True,
        )

        if st.button("Envoyer le feedback", use_container_width=True):
            feedback_data = {
                "data": st.session_state["last_input"],
                "prediction": last_pred,
                "true_label": true_label,
            }
            try:
                with st.spinner("Envoi en cours..."):
                    fb_response = requests.post(f"{API_URL}/feedback", json=feedback_data, timeout=30)

                if fb_response.status_code == 200:
                    fb_result = fb_response.json()
                    st.markdown("""
                    <div class="feedback-success">Feedback enregistre avec succes !</div>
                    """, unsafe_allow_html=True)

                    cols = st.columns(3)
                    with cols[0]:
                        st.metric("Total echantillons", fb_result.get("total_samples", "N/A"))
                    if fb_result.get("retrained", False):
                        with cols[1]:
                            st.metric("Nouvelle Accuracy", f"{fb_result.get('new_accuracy', 0):.2%}")
                        with cols[2]:
                            st.metric("Nouveau F1-Score", f"{fb_result.get('new_f1_score', 0):.2%}")
                        st.balloons()
                        st.success("Le modele a ete re-entraine automatiquement !")
                    else:
                        with cols[1]:
                            st.metric("Prochain re-entrainement", f"Dans {fb_result.get('next_retrain_at', '?')} feedbacks")
                else:
                    st.error(f"Erreur : {fb_response.text}")
            except Exception as e:
                st.error(f"Erreur : {str(e)}")


# ─────────────────────────────────────
# TAB 4 — A PROPOS
# ─────────────────────────────────────
with tab_about:

    # ── Presentation du projet ──
    st.markdown("""
    <div class="med-card">
        <h3>A propos de DiabetAI Pro</h3>
        <p class="card-sub">Systeme MLOps complet de prediction du risque de diabete</p>
        <p style="color:#334155; font-size:0.92rem; line-height:1.7; margin:12px 0 0 0;">
            <strong>DiabetAI Pro</strong> est une application de prediction du risque de diabete
            basee sur l'intelligence artificielle. Elle s'appuie sur le dataset
            <strong>Pima Indians Diabetes</strong> (768 observations, 8 features medicales) pour
            entrainer un modele de classification capable d'estimer la probabilite
            qu'un patient soit atteint de diabete de type 2.<br><br>
            Le projet integre une pipeline <strong>MLOps complete</strong> : entrainement automatise,
            serving via API REST, interface utilisateur interactive, systeme de feedback
            pour le re-entrainement continu, et monitoring des performances et du data drift
            via <strong>Evidently AI</strong>.
        </p>
    </div>
    """, unsafe_allow_html=True)

   

    # ── Systeme de seuils ──
    st.markdown("""
    <div class="med-card">
        <h3>Systeme de seuils de risque</h3>
        <p class="card-sub">4 niveaux de gravite bases sur la probabilite retournee par le modele</p>
        <table class="threshold-table">
            <thead>
                <tr>
                    <th>Niveau</th>
                    <th>Probabilite</th>
                    <th>Action</th>
                    <th>Orientation</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td><span class="level-dot" style="background:#10b981;"></span>Risque faible</td>
                    <td><strong>0% &ndash; 29%</strong></td>
                    <td>Encouragement et prevention</td>
                    <td>Conseils de vie saine (alimentation, sport, sommeil)</td>
                </tr>
                <tr>
                    <td><span class="level-dot" style="background:#0ea5e9;"></span>Risque modere faible</td>
                    <td><strong>30% &ndash; 49%</strong></td>
                    <td>Surveillance recommandee</td>
                    <td>Ajustements du mode de vie, bilan sanguin annuel</td>
                </tr>
                <tr>
                    <td><span class="level-dot" style="background:#f59e0b;"></span>Risque modere eleve</td>
                    <td><strong>50% &ndash; 69%</strong></td>
                    <td>Consultation medicale</td>
                    <td>Lien Doctolib vers medecin generaliste pour bilan</td>
                </tr>
                <tr>
                    <td><span class="level-dot" style="background:#ef4444;"></span>Risque eleve</td>
                    <td><strong>70% &ndash; 100%</strong></td>
                    <td>Urgence medicale</td>
                    <td>Liens Doctolib endocrinologue + diabetologue, numeros d'urgence (SAMU, SOS Medecins)</td>
                </tr>
            </tbody>
        </table>
        <div class="disclaimer-box">
            <span class="disc-icon">\u26A0\uFE0F</span>
            <span class="disc-text">
                Ces seuils sont definis a titre indicatif pour orienter l'utilisateur.
                Le modele fournit une <strong>estimation probabiliste</strong> et ne remplace en aucun cas un diagnostic medical.
                Seul un professionnel de sante est habilite a poser un diagnostic de diabete.
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)



# ═══════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════
st.markdown("""
<div class="app-footer">
    DiabetAI Pro v2.5 &mdash; Systeme MLOps complet<br>
    Construit avec Streamlit, FastAPI & Plotly<br>
    <span style="color:#94a3b8;">Cet outil est une aide a la decision. Consultez toujours un professionnel de sante.</span>
</div>
""", unsafe_allow_html=True)
