import streamlit as st
import requests
import json
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# ===============================
# CONFIGURATION DE LA PAGE
# ===============================
st.set_page_config(
    page_title="DiabetAI Pro",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===============================
# CSS CUSTOM POUR UN DESIGN INCROYABLE
# ===============================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .main {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .header-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        text-align: center;
    }
    
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        color: #64748b;
        font-size: 1.1rem;
        margin-top: 0;
    }
    
    .card {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.07);
        margin-bottom: 1.5rem;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.15);
    }
    
    .result-card-danger {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(255, 107, 107, 0.3);
        animation: slideIn 0.5s ease;
    }
    
    .result-card-success {
        background: linear-gradient(135deg, #51cf66 0%, #37b24d 100%);
        color: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(81, 207, 102, 0.3);
        animation: slideIn 0.5s ease;
    }
    
    .doctor-card {
        background: linear-gradient(135deg, #fa5252 0%, #e03131 100%);
        color: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(250, 82, 82, 0.4);
        margin-top: 1rem;
        animation: pulse 2s ease-in-out infinite;
    }
    
    .doctor-button {
        background: white;
        color: #fa5252;
        border: none;
        border-radius: 12px;
        padding: 1rem 2rem;
        font-weight: 700;
        font-size: 1.1rem;
        margin: 0.5rem;
        cursor: pointer;
        transition: all 0.3s ease;
        display: inline-block;
        text-decoration: none;
    }
    
    .doctor-button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
    }
    
    .health-indicator {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
        margin-left: 0.5rem;
    }
    
    .indicator-normal {
        background: #d3f9d8;
        color: #2b8a3e;
    }
    
    .indicator-warning {
        background: #fff3bf;
        color: #e67700;
    }
    
    .indicator-danger {
        background: #ffe3e3;
        color: #c92a2a;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: scale(1);
        }
        50% {
            transform: scale(1.02);
        }
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    .stNumberInput > div > div > input,
    .stSlider > div > div > div {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        transition: border-color 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# URL de l'API
API_URL = "http://serving-api:8080"

# Initialiser l'historique si nécessaire
if 'history' not in st.session_state:
    st.session_state['history'] = []

# ===============================
# FONCTIONS UTILITAIRES
# ===============================
def get_health_indicator(value, param_name):
    """Retourne un indicateur de santé (Normal/Warning/Danger)"""
    ranges = {
        'Glucose': {'normal': (70, 140), 'warning': (140, 180), 'danger': (180, 300)},
        'BloodPressure': {'normal': (60, 90), 'warning': (90, 110), 'danger': (110, 200)},
        'BMI': {'normal': (18.5, 25), 'warning': (25, 30), 'danger': (30, 70)},
        'Age': {'normal': (0, 45), 'warning': (45, 60), 'danger': (60, 120)},
        'Insulin': {'normal': (16, 166), 'warning': (166, 300), 'danger': (300, 1000)},
    }
    
    if param_name not in ranges:
        return "normal", "Normal"
    
    r = ranges[param_name]
    
    if r['normal'][0] <= value <= r['normal'][1]:
        return "normal", "✅ Normal"
    elif r['warning'][0] < value <= r['warning'][1]:
        return "warning", "⚠️ Attention"
    else:
        return "danger", "🚨 Élevé"

def get_recommendations(input_data, prediction):
    """Génère des recommandations personnalisées"""
    recommendations = []
    
    if input_data['Glucose'] > 140:
        recommendations.append("🩸 **Glucose élevé**: Réduisez les sucres raffinés et consultez un médecin")
    
    if input_data['BMI'] > 30:
        recommendations.append("⚖️ **BMI élevé**: Adoptez une alimentation équilibrée et faites de l'exercice régulier")
    
    if input_data['BloodPressure'] > 90:
        recommendations.append("💓 **Pression élevée**: Réduisez le sel, gérez le stress et consultez votre médecin")
    
    if input_data['Age'] > 45 and prediction == 1:
        recommendations.append("🎂 **Facteur d'âge**: Surveillance médicale recommandée (risque accru)")
    
    if input_data['Insulin'] > 200:
        recommendations.append("💉 **Insuline élevée**: Consultez un endocrinologue pour évaluation")
    
    if not recommendations:
        recommendations.append("💚 **Valeurs normales**: Maintenez votre mode de vie sain")
    
    return recommendations

# ===============================
# HEADER AVEC BOUTON INFO
# ===============================
col_title, col_info = st.columns([5, 1])

with col_title:
    st.markdown("""
    <div class="header-container">
        <h1 class="main-title">🏥 DiabetAI Pro</h1>
        <p class="subtitle">Système de prédiction intelligent basé sur l'IA | Analyse médicale avancée</p>
    </div>
    """, unsafe_allow_html=True)

with col_info:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("ℹ️ À propos", key="info_button"):
        st.session_state['show_info'] = not st.session_state.get('show_info', False)

# Modal "À propos"
if st.session_state.get('show_info', False):
    with st.expander("📚 Informations sur le système", expanded=True):
        st.markdown("""
        ### 🎯 DiabetAI Pro - Système MLOps Complet
        
        #### 🤖 Technologie
        - **Modèle**: Random Forest Classifier (100 arbres)
        - **Preprocessing**: StandardScaler + PCA (5 composantes)
        - **Framework**: FastAPI + Streamlit + Plotly
        - **Infrastructure**: Docker + Docker Compose
        
        #### 🔄 Fonctionnalités
        - ✅ Prédiction en temps réel avec indicateurs de santé
        - ✅ Ré-entraînement automatique (tous les 10 feedbacks)
        - ✅ Monitoring des performances (Evidently AI)
        - ✅ Recommandations personnalisées
        - ✅ Redirection médicale automatique
        - ✅ Architecture microservices
        
        #### 📊 Features du modèle
        1. **Pregnancies** - Nombre de grossesses
        2. **Glucose** - Concentration de glucose plasmatique (mg/dL)
        3. **Blood Pressure** - Pression artérielle diastolique (mm Hg)
        4. **Skin Thickness** - Épaisseur du pli cutané du triceps (mm)
        5. **Insulin** - Insuline sérique 2h (μU/mL)
        6. **BMI** - Indice de masse corporelle (kg/m²)
        7. **Diabetes Pedigree Function** - Score génétique (0-3)
        8. **Age** - Âge du patient (années)
        
        #### 🏥 Valeurs de référence
        - **Glucose normal**: 70-140 mg/dL
        - **Pression normale**: 60-90 mm Hg
        - **BMI normal**: 18.5-25
        - **Insuline normale**: 16-166 μU/mL
        
        #### 🔗 Endpoints API
        - `POST /predict` - Obtenir une prédiction
        - `POST /feedback` - Envoyer un feedback
        - `GET /health` - Vérifier l'état de l'API
        
        ---
        **Version 2.1** | Made with ❤️ using **Streamlit**, **FastAPI** & **Plotly**
        """)

# ===============================
# VÉRIFICATION DE L'API
# ===============================
try:
    health_response = requests.get(f"{API_URL}/health", timeout=2)
    if health_response.status_code == 200:
        st.markdown("""
        <div style="background: #d3f9d8; color: #2b8a3e; padding: 1rem; border-radius: 10px; text-align: center; margin-bottom: 1rem;">
            <strong>✅ API connectée et opérationnelle</strong>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.error("❌ Problème de connexion à l'API")
except:
    st.error("❌ API non disponible. Démarrez le conteneur serving-api")

# ===============================
# FORMULAIRE DE SAISIE AMÉLIORÉ
# ===============================
st.markdown("""
<div class="card">
    <h2 style="color: #667eea; margin-top: 0;">👤 Informations du Patient</h2>
    <p style="color: #64748b;">Saisissez les données médicales pour obtenir une analyse</p>
</div>
""", unsafe_allow_html=True)

# Deux colonnes pour le formulaire
col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 📋 Données cliniques")
    
    pregnancies = st.number_input(
        "🤰 Nombre de grossesses", 
        min_value=0, max_value=20, value=1, step=1,
        help="Nombre de fois enceinte"
    )
    
    glucose = st.number_input(
        "🩸 Glucose (mg/dL)", 
        min_value=0, max_value=300, value=120, step=1,
        help="Concentration de glucose plasmatique à jeun"
    )
    glucose_status, glucose_label = get_health_indicator(glucose, 'Glucose')
    st.markdown(f'<span class="health-indicator indicator-{glucose_status}">{glucose_label}</span>', unsafe_allow_html=True)
    
    blood_pressure = st.number_input(
        "💓 Pression artérielle (mm Hg)", 
        min_value=0, max_value=200, value=70, step=1,
        help="Pression artérielle diastolique"
    )
    bp_status, bp_label = get_health_indicator(blood_pressure, 'BloodPressure')
    st.markdown(f'<span class="health-indicator indicator-{bp_status}">{bp_label}</span>', unsafe_allow_html=True)
    
    skin_thickness = st.number_input(
        "📏 Épaisseur de la peau (mm)", 
        min_value=0, max_value=100, value=20, step=1,
        help="Épaisseur du pli cutané du triceps"
    )

with col2:
    st.markdown("#### 🔬 Données biométriques")
    
    insulin = st.number_input(
        "💉 Insuline (μU/mL)", 
        min_value=0, max_value=1000, value=80, step=1,
        help="Insuline sérique 2 heures après glucose"
    )
    insulin_status, insulin_label = get_health_indicator(insulin, 'Insulin')
    st.markdown(f'<span class="health-indicator indicator-{insulin_status}">{insulin_label}</span>', unsafe_allow_html=True)
    
    bmi = st.number_input(
        "⚖️ BMI", 
        min_value=0.0, max_value=70.0, value=25.0, step=0.1,
        help="Indice de masse corporelle (kg/m²)"
    )
    bmi_status, bmi_label = get_health_indicator(bmi, 'BMI')
    st.markdown(f'<span class="health-indicator indicator-{bmi_status}">{bmi_label}</span>', unsafe_allow_html=True)
    
    # FIX: Fonction de pedigree avec input text pour saisie libre
    st.markdown("🧬 **Fonction de pedigree du diabète**")
    dpf = st.text_input(
        "Valeur (0.000 - 3.000)",
        value="0.500",
        help="Fonction de pedigree du diabète - Score génétique",
        key="dpf_input"
    )
    # Slider en complément
    dpf_slider = st.slider(
        "Ou utilisez le slider",
        min_value=0.000,
        max_value=3.000,
        value=0.500,
        step=0.001,
        format="%.3f",
        key="dpf_slider"
    )
    
    # Prendre la valeur du slider si modifié, sinon du text input
    try:
        dpf_value = float(dpf) if dpf else dpf_slider
        if dpf_value < 0 or dpf_value > 3:
            dpf_value = 0.5
    except:
        dpf_value = dpf_slider
    
    age = st.number_input(
        "🎂 Âge (années)", 
        min_value=1, max_value=120, value=30, step=1,
        help="Âge du patient"
    )
    age_status, age_label = get_health_indicator(age, 'Age')
    st.markdown(f'<span class="health-indicator indicator-{age_status}">{age_label}</span>', unsafe_allow_html=True)

# ===============================
# BOUTON DE PRÉDICTION
# ===============================
st.markdown("<br>", unsafe_allow_html=True)
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_button = st.button("🔮 ANALYSER LE RISQUE", type="primary", use_container_width=True)

# ===============================
# TRAITEMENT DE LA PRÉDICTION
# ===============================
if predict_button:
    input_data = {
        "Pregnancies": float(pregnancies),
        "Glucose": float(glucose),
        "BloodPressure": float(blood_pressure),
        "SkinThickness": float(skin_thickness),
        "Insulin": float(insulin),
        "BMI": float(bmi),
        "DiabetesPedigreeFunction": float(dpf_value),
        "Age": float(age)
    }
    
    try:
        with st.spinner("🔄 Analyse en cours..."):
            response = requests.post(
                f"{API_URL}/predict",
                json=input_data,
                timeout=10
            )
        
        if response.status_code == 200:
            result = response.json()
            
            # Stocker dans la session
            st.session_state['last_prediction'] = result['prediction']
            st.session_state['last_input'] = input_data
            st.session_state['last_probability'] = result['probability']
            
            # Ajouter à l'historique
            st.session_state['history'].append({
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'prediction': result['prediction'],
                'probability': result['probability'],
                'glucose': glucose,
                'bmi': bmi
            })
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Déterminer le style selon le risque
            if result['prediction'] == 1:
                card_class = "result-card-danger"
                icon = "⚠️"
                status_text = "RISQUE ÉLEVÉ DE DIABÈTE DÉTECTÉ"
                progress_color = "linear-gradient(90deg, #ff6b6b, #ee5a6f)"
            else:
                card_class = "result-card-success"
                icon = "✅"
                status_text = "RISQUE FAIBLE - PAS DE DIABÈTE"
                progress_color = "linear-gradient(90deg, #51cf66, #37b24d)"
            
            # Card de résultat
            st.markdown(f"""
            <div class="{card_class}">
                <h1 style="margin-top: 0; font-size: 2.5rem;">{icon} {status_text}</h1>
                <p style="font-size: 1.1rem; opacity: 0.95;">Analyse basée sur {len(input_data)} indicateurs médicaux</p>
            </div>
            """, unsafe_allow_html=True)
            
            # SI DIABÈTE DÉTECTÉ = REDIRECTION MÉDICALE (FIX DU HTML)
            if result['prediction'] == 1:
                st.markdown('<div class="doctor-card">', unsafe_allow_html=True)
                st.markdown("## 🚨 ACTION MÉDICALE REQUISE")
                st.markdown("""
                Le système a détecté un **risque élevé de diabète**. Il est **IMPÉRATIF** 
                de consulter un professionnel de santé dans les plus brefs délais.
                """)
                
                st.markdown("### 📞 Contacts médicaux d'urgence :")
                st.markdown("""
                - **Médecin traitant** : Prenez RDV rapidement  
                - **SOS Médecins** : 3624 (24h/24)  
                - **SAMU** : 15 (urgences vitales)  
                - **Pharmacie de garde** : 3237
                """)
                
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    st.markdown("""
                    <a href="https://www.doctolib.fr/endocrinologue" target="_blank" class="doctor-button">
                        🏥 PRENDRE RDV EN LIGNE (Doctolib)
                    </a>
                    """, unsafe_allow_html=True)
                
                with col_btn2:
                    st.markdown("""
                    <a href="https://www.ameli.fr/assure/sante/urgence/numeros-urgence" target="_blank" class="doctor-button">
                        📱 AUTRES CONTACTS MÉDICAUX
                    </a>
                    """, unsafe_allow_html=True)
                
                st.markdown("---")
                st.markdown("""
                ⚡ **Ne tardez pas** : Plus le diabète est diagnostiqué tôt, 
                mieux il peut être géré et traité.
                """)
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Jauge de risque + Métriques
            col_gauge1, col_gauge2 = st.columns([2, 1])
            
            with col_gauge1:
                fig = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = result['probability'] * 100,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Niveau de Risque (%)", 'font': {'size': 24, 'color': '#334155'}},
                    delta = {'reference': 50, 'increasing': {'color': "#ff6b6b"}},
                    gauge = {
                        'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#334155"},
                        'bar': {'color': "#667eea"},
                        'bgcolor': "white",
                        'borderwidth': 2,
                        'bordercolor': "#e2e8f0",
                        'steps': [
                            {'range': [0, 30], 'color': '#d3f9d8'},
                            {'range': [30, 70], 'color': '#fff3bf'},
                            {'range': [70, 100], 'color': '#ffe3e3'}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 50
                        }
                    }
                ))
                
                fig.update_layout(
                    paper_bgcolor = "rgba(0,0,0,0)",
                    plot_bgcolor = "rgba(0,0,0,0)",
                    font = {'color': "#334155", 'family': "Inter"},
                    height = 300
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col_gauge2:
                st.markdown("<br><br>", unsafe_allow_html=True)
                st.metric(
                    label="Probabilité",
                    value=f"{result['probability']:.1%}",
                    delta=f"{result['probability']*100 - 50:.1f}% vs seuil"
                )
                st.metric(
                    label="Prédiction",
                    value="Diabète" if result['prediction'] == 1 else "Sain"
                )
                st.metric(
                    label="Confiance",
                    value="Élevée" if result['probability'] > 0.7 or result['probability'] < 0.3 else "Moyenne"
                )
            
            # Recommandations personnalisées
            st.markdown("<br>", unsafe_allow_html=True)
            recommendations = get_recommendations(input_data, result['prediction'])
            
            st.markdown("""
            <div class="card">
                <h3 style="color: #667eea; margin-top: 0;">💡 Recommandations Personnalisées</h3>
            </div>
            """, unsafe_allow_html=True)
            
            for rec in recommendations:
                st.markdown(f"- {rec}")
            
            # Graphique de comparaison des valeurs
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("""
            <div class="card">
                <h3 style="color: #667eea; margin-top: 0;">📊 Vos valeurs vs Normales</h3>
            </div>
            """, unsafe_allow_html=True)
            
            # Créer un graphique radar
            categories = ['Glucose', 'Pression', 'BMI', 'Insuline', 'Âge']
            
            # Normaliser les valeurs pour le radar (échelle 0-100)
            patient_values = [
                (glucose / 300) * 100,
                (blood_pressure / 200) * 100,
                (bmi / 70) * 100,
                (insulin / 1000) * 100,
                (age / 120) * 100
            ]
            
            normal_values = [
                (105 / 300) * 100,  # Glucose moyen normal
                (75 / 200) * 100,   # Pression moyenne normale
                (22 / 70) * 100,    # BMI moyen normal
                (90 / 1000) * 100,  # Insuline moyenne normale
                (35 / 120) * 100    # Âge moyen
            ]
            
            fig_radar = go.Figure()
            
            fig_radar.add_trace(go.Scatterpolar(
                r=patient_values,
                theta=categories,
                fill='toself',
                name='Vos valeurs',
                line_color='#667eea'
            ))
            
            fig_radar.add_trace(go.Scatterpolar(
                r=normal_values,
                theta=categories,
                fill='toself',
                name='Valeurs normales',
                line_color='#51cf66'
            ))
            
            fig_radar.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        range=[0, 100]
                    )
                ),
                showlegend=True,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={'family': "Inter"},
                height=400
            )
            
            st.plotly_chart(fig_radar, use_container_width=True)
            
            # Détails techniques
            with st.expander("🔍 Voir les détails techniques"):
                st.json(result)
        
        else:
            st.error(f"❌ Erreur lors de la prédiction: {response.text}")
    
    except Exception as e:
        st.error(f"❌ Erreur: {str(e)}")

# ===============================
# HISTORIQUE DES ANALYSES
# ===============================
if st.session_state.get('history') and len(st.session_state['history']) > 0:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h3 style="color: #667eea; margin-top: 0;">📜 Historique de vos analyses</h3>
    </div>
    """, unsafe_allow_html=True)
    
    for i, entry in enumerate(reversed(st.session_state['history'][-5:])):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.write(f"🕐 {entry['timestamp']}")
        with col2:
            st.write(f"{'⚠️ Diabète' if entry['prediction'] == 1 else '✅ Sain'}")
        with col3:
            st.write(f"📊 {entry['probability']:.1%}")
        with col4:
            st.write(f"🩸 Glucose: {entry['glucose']}")

# ===============================
# SECTION FEEDBACK
# ===============================
st.markdown("<br><br>", unsafe_allow_html=True)

if 'last_prediction' in st.session_state:
    st.markdown("""
    <div class="card">
        <h2 style="color: #667eea; margin-top: 0;">💬 Feedback pour améliorer le modèle</h2>
        <p style="color: #64748b;">
            Connaissez-vous le diagnostic réel ? Aidez-nous à améliorer la précision du modèle.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col_fb1, col_fb2 = st.columns([2, 2])
    
    with col_fb1:
        true_label = st.selectbox(
            "🏥 Diagnostic réel confirmé",
            options=[0, 1],
            format_func=lambda x: "✅ Pas de diabète" if x == 0 else "⚠️ Diabète confirmé",
            help="Sélectionnez le diagnostic médical réel"
        )
    
    with col_fb2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📤 ENVOYER LE FEEDBACK", type="secondary", use_container_width=True):
            feedback_data = {
                "data": st.session_state['last_input'],
                "prediction": st.session_state['last_prediction'],
                "true_label": true_label
            }
            
            try:
                with st.spinner("⏳ Envoi en cours..."):
                    response = requests.post(
                        f"{API_URL}/feedback",
                        json=feedback_data,
                        timeout=30
                    )
                
                if response.status_code == 200:
                    result = response.json()
                    st.success("✅ Feedback enregistré avec succès!")
                    
                    col_stat1, col_stat2, col_stat3 = st.columns(3)
                    
                    with col_stat1:
                        st.metric("📊 Total échantillons", result['total_samples'])
                    
                    if result.get('retrained', False):
                        with col_stat2:
                            st.metric("🎯 Nouvelle Accuracy", f"{result.get('new_accuracy', 0):.2%}")
                        with col_stat3:
                            st.metric("📈 Nouveau F1-Score", f"{result.get('new_f1_score', 0):.2%}")
                        st.balloons()
                        st.success("🎉 Le modèle a été ré-entraîné automatiquement!")
                    else:
                        with col_stat2:
                            next_retrain = result.get('next_retrain_at', 0)
                            st.metric("⏭️ Prochain ré-entraînement", f"Dans {next_retrain} feedbacks")
                else:
                    st.error(f"❌ Erreur: {response.text}")
            except Exception as e:
                st.error(f"❌ Erreur: {str(e)}")
else:
    st.markdown("""
    <div class="card">
        <p style="color: #64748b; text-align: center; margin: 0;">
            ℹ️ Effectuez d'abord une prédiction pour pouvoir envoyer un feedback
        </p>
    </div>
    """, unsafe_allow_html=True)

# ===============================
# FOOTER
# ===============================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; color: white; padding: 2rem; background: rgba(255, 255, 255, 0.1); border-radius: 15px; backdrop-filter: blur(10px);">
    <p style="margin: 0; font-size: 0.9rem;">
        🏥 DiabetAI Pro v2.1 | Made with ❤️ using Streamlit, FastAPI & Plotly | MLOps Pipeline
    </p>
    <p style="margin: 0.5rem 0 0 0; font-size: 0.8rem; opacity: 0.8;">
        ⚠️ Cet outil est une aide à la décision. Consultez toujours un professionnel de santé.
    </p>
</div>
""", unsafe_allow_html=True)
