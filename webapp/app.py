# """
# Interface web Streamlit pour la prédiction de diabète
# Permet de tester le modèle et d'envoyer des feedbacks
# """
# import streamlit as st
# import requests
# import json

# # Configuration de la page
# st.set_page_config(
#     page_title="Diabetes Prediction",
#     page_icon="🏥",
#     layout="wide"
# )

# # URL de l'API
# API_URL = "http://serving-api:8080"

# # ===============================
# # INTERFACE UTILISATEUR
# # ===============================
# st.title("🏥 Système de Prédiction du Diabète")
# st.markdown("---")

# # Description
# st.markdown("""
# Cette application utilise un modèle de Machine Learning pour prédire le risque de diabète 
# basé sur plusieurs indicateurs médicaux.
# """)

# # Vérification de l'état de l'API
# try:
#     health_response = requests.get(f"{API_URL}/health", timeout=2)
#     if health_response.status_code == 200:
#         st.success("✅ API connectée et fonctionnelle")
#     else:
#         st.error("❌ Problème de connexion à l'API")
# except:
#     st.error("❌ API non disponible. Assurez-vous que le conteneur serving-api est démarré.")

# st.markdown("---")

# # ===============================
# # FORMULAIRE DE SAISIE
# # ===============================
# st.header("📋 Saisir les informations du patient")

# col1, col2 = st.columns(2)

# with col1:
#     pregnancies = st.number_input(
#         "Nombre de grossesses", 
#         min_value=0, max_value=20, value=1, step=1,
#         help="Nombre de fois enceinte"
#     )
    
#     glucose = st.number_input(
#         "Glucose (mg/dL)", 
#         min_value=0, max_value=300, value=120, step=1,
#         help="Concentration de glucose plasmatique"
#     )
    
#     blood_pressure = st.number_input(
#         "Pression artérielle (mm Hg)", 
#         min_value=0, max_value=200, value=70, step=1,
#         help="Pression artérielle diastolique"
#     )
    
#     skin_thickness = st.number_input(
#         "Épaisseur de la peau (mm)", 
#         min_value=0, max_value=100, value=20, step=1,
#         help="Épaisseur du pli cutané du triceps"
#     )

# with col2:
#     insulin = st.number_input(
#         "Insuline (μU/mL)", 
#         min_value=0, max_value=1000, value=80, step=1,
#         help="Insuline sérique 2 heures"
#     )
    
#     bmi = st.number_input(
#         "BMI (Indice de Masse Corporelle)", 
#         min_value=0.0, max_value=70.0, value=25.0, step=0.1,
#         help="Indice de masse corporelle (poids en kg/(taille en m)^2)"
#     )
    
#     dpf = st.number_input(
#         "Fonction de pedigree du diabète", 
#         min_value=0.0, max_value=3.0, value=0.5, step=0.001,
#         help="Fonction de pedigree du diabète"
#     )
    
#     age = st.number_input(
#         "Âge (années)", 
#         min_value=1, max_value=120, value=30, step=1,
#         help="Âge du patient"
#     )

# st.markdown("---")

# # ===============================
# # PRÉDICTION
# # ===============================
# st.header("🔮 Prédiction")

# if st.button("🚀 Obtenir la prédiction", type="primary", use_container_width=True):
#     # Préparation des données
#     input_data = {
#         "Pregnancies": float(pregnancies),
#         "Glucose": float(glucose),
#         "BloodPressure": float(blood_pressure),
#         "SkinThickness": float(skin_thickness),
#         "Insulin": float(insulin),
#         "BMI": float(bmi),
#         "DiabetesPedigreeFunction": float(dpf),
#         "Age": float(age)
#     }
    
#     try:
#         # Appel à l'API
#         with st.spinner("⏳ Analyse en cours..."):
#             response = requests.post(
#                 f"{API_URL}/predict",
#                 json=input_data,
#                 timeout=10
#             )
        
#         if response.status_code == 200:
#             result = response.json()
            
#             # Stocker le résultat dans la session
#             st.session_state['last_prediction'] = result['prediction']
#             st.session_state['last_input'] = input_data
            
#             # Affichage du résultat
#             st.markdown("### 📊 Résultat de l'analyse")
            
#             if result['prediction'] == 1:
#                 st.error(f"⚠️ **{result['message']}**")
#                 st.markdown(f"**Probabilité:** {result['probability']:.2%}")
#                 st.warning("⚕️ Recommandation: Consultez un professionnel de santé")
#             else:
#                 st.success(f"✅ **{result['message']}**")
#                 st.markdown(f"**Probabilité:** {result['probability']:.2%}")
#                 st.info("💚 Continuez à maintenir un mode de vie sain")
            
#             # Afficher les détails
#             with st.expander("📋 Voir les détails de l'analyse"):
#                 st.json(result)
#         else:
#             st.error(f"❌ Erreur lors de la prédiction: {response.text}")
    
#     except requests.exceptions.RequestException as e:
#         st.error(f"❌ Erreur de connexion à l'API: {str(e)}")
#     except Exception as e:
#         st.error(f"❌ Erreur inattendue: {str(e)}")

# st.markdown("---")

# # ===============================
# # FEEDBACK
# # ===============================
# st.header("💬 Feedback (optionnel)")

# st.markdown("""
# Si vous connaissez le diagnostic réel, vous pouvez nous aider à améliorer le modèle 
# en fournissant un feedback. Cela permet au système d'apprendre continuellement.
# """)

# # Vérifier si une prédiction a été faite
# if 'last_prediction' in st.session_state:
#     col1, col2 = st.columns([2, 1])
    
#     with col1:
#         true_label = st.selectbox(
#             "Diagnostic réel du patient",
#             options=[0, 1],
#             format_func=lambda x: "Pas de diabète (0)" if x == 0 else "Diabète (1)",
#             help="Sélectionnez le diagnostic réel si vous le connaissez"
#         )
    
#     with col2:
#         st.markdown("###")  # Espacement
#         if st.button("📤 Envoyer le feedback", type="secondary", use_container_width=True):
#             feedback_data = {
#                 "data": st.session_state['last_input'],
#                 "prediction": st.session_state['last_prediction'],
#                 "true_label": true_label
#             }
            
#             try:
#                 with st.spinner("⏳ Envoi du feedback..."):
#                     response = requests.post(
#                         f"{API_URL}/feedback",
#                         json=feedback_data,
#                         timeout=30  # Plus long car peut déclencher un ré-entraînement
#                     )
                
#                 if response.status_code == 200:
#                     result = response.json()
#                     st.success("✅ Feedback enregistré avec succès!")
                    
#                     # Afficher les informations
#                     st.info(f"📊 Total d'échantillons: {result['total_samples']}")
                    
#                     if result.get('retrained', False):
#                         st.success("🎉 Le modèle a été ré-entraîné automatiquement!")
#                         st.metric("Nouvelle Accuracy", f"{result.get('new_accuracy', 0):.2%}")
#                         st.metric("Nouveau F1-Score", f"{result.get('new_f1_score', 0):.2%}")
#                     else:
#                         next_retrain = result.get('next_retrain_at', 0)
#                         st.info(f"⏭️ Prochain ré-entraînement dans {next_retrain} feedbacks")
#                 else:
#                     st.error(f"❌ Erreur lors de l'envoi du feedback: {response.text}")
            
#             except requests.exceptions.RequestException as e:
#                 st.error(f"❌ Erreur de connexion: {str(e)}")
#             except Exception as e:
#                 st.error(f"❌ Erreur inattendue: {str(e)}")
# else:
#     st.info("ℹ️ Effectuez d'abord une prédiction pour pouvoir envoyer un feedback")

# # ===============================
# # SIDEBAR - INFORMATIONS
# # ===============================
# with st.sidebar:
#     st.header("ℹ️ À propos")
#     st.markdown("""
#     ### Système MLOps
    
#     Cette application démontre un pipeline MLOps complet:
    
#     - 🤖 **Modèle**: Random Forest avec PCA
#     - 🔄 **Ré-entraînement**: Automatique tous les 10 feedbacks
#     - 📊 **Monitoring**: Suivi des performances
#     - 🐳 **Déploiement**: Docker & Docker Compose
    
#     ### Features du modèle
#     - Pregnancies (Grossesses)
#     - Glucose
#     - Blood Pressure (Pression artérielle)
#     - Skin Thickness (Épaisseur de la peau)
#     - Insulin
#     - BMI (Indice de masse corporelle)
#     - Diabetes Pedigree Function
#     - Age
    
#     ### Endpoints API
#     - `POST /predict` - Prédiction
#     - `POST /feedback` - Feedback
#     - `GET /health` - Santé de l'API
#     """)
    
#     st.markdown("---")
#     st.markdown("Made with ❤️ using Streamlit & FastAPI")


"""
DiabetAI Pro - Interface web moderne pour la prédiction de diabète
Design professionnel avec visualisations interactives
"""
import streamlit as st
import requests
import json
import plotly.graph_objects as go

# ===============================
# CONFIGURATION DE LA PAGE
# ===============================
st.set_page_config(
    page_title="DiabetAI Pro",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"  # Sidebar fermée par défaut
)

# ===============================
# CSS CUSTOM POUR UN DESIGN INCROYABLE
# ===============================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Reset et style général */
    .main {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    /* Conteneur principal */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Header stylisé */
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
    
    /* Cards */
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
    
    /* Résultat positif (diabète) */
    .result-card-danger {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(255, 107, 107, 0.3);
        animation: slideIn 0.5s ease;
    }
    
    /* Résultat négatif (pas de diabète) */
    .result-card-success {
        background: linear-gradient(135deg, #51cf66 0%, #37b24d 100%);
        color: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(81, 207, 102, 0.3);
        animation: slideIn 0.5s ease;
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
    
    /* Boutons */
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
    
    /* Input fields */
    .stNumberInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        padding: 0.5rem;
        transition: border-color 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9rem;
    }
    
    .status-success {
        background: #d3f9d8;
        color: #2b8a3e;
    }
    
    .status-danger {
        background: #ffe3e3;
        color: #c92a2a;
    }
    
    /* Modal pour "À propos" */
    .info-modal {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
    }
    
    /* Progress bar custom */
    .risk-progress {
        height: 30px;
        border-radius: 15px;
        background: #e2e8f0;
        overflow: hidden;
        margin: 1rem 0;
    }
    
    .risk-progress-fill {
        height: 100%;
        border-radius: 15px;
        transition: width 1s ease;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 600;
    }
    
    /* Animations */
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.5;
        }
    }
    
    .pulse {
        animation: pulse 2s ease-in-out infinite;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# URL de l'API
API_URL = "http://serving-api:8080"

# ===============================
# HEADER AVEC BOUTON INFO
# ===============================
col_title, col_info = st.columns([5, 1])

with col_title:
    st.markdown("""
    <div class="header-container">
        <h1 class="main-title">🏥 DiabetAI Pro</h1>
        <p class="subtitle">Système de prédiction intelligent basé sur l'IA</p>
    </div>
    """, unsafe_allow_html=True)

with col_info:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("ℹ️ À propos", key="info_button"):
        st.session_state['show_info'] = not st.session_state.get('show_info', False)

# Modal "À propos" (s'affiche quand on clique sur le bouton)
if st.session_state.get('show_info', False):
    with st.expander("📚 Informations sur le système", expanded=True):
        st.markdown("""
        ### 🎯 DiabetAI Pro - Système MLOps Complet
        
        #### 🤖 Technologie
        - **Modèle**: Random Forest Classifier
        - **Preprocessing**: StandardScaler + PCA (5 composantes)
        - **Framework**: FastAPI + Streamlit
        - **Infrastructure**: Docker + Docker Compose
        
        #### 🔄 Fonctionnalités
        - ✅ Prédiction en temps réel
        - ✅ Ré-entraînement automatique (tous les 10 feedbacks)
        - ✅ Monitoring des performances
        - ✅ Architecture microservices
        
        #### 📊 Features du modèle
        1. **Pregnancies** - Nombre de grossesses
        2. **Glucose** - Concentration de glucose plasmatique
        3. **Blood Pressure** - Pression artérielle diastolique
        4. **Skin Thickness** - Épaisseur du pli cutané
        5. **Insulin** - Insuline sérique
        6. **BMI** - Indice de masse corporelle
        7. **Diabetes Pedigree Function** - Fonction génétique
        8. **Age** - Âge du patient
        
        #### 🔗 Endpoints API
        - `POST /predict` - Obtenir une prédiction
        - `POST /feedback` - Envoyer un feedback
        - `GET /health` - Vérifier l'état de l'API
        
        ---
        Made with ❤️ using **Streamlit** & **FastAPI**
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
# FORMULAIRE DE SAISIE (DESIGN MODERNE)
# ===============================
st.markdown("""
<div class="card">
    <h2 style="color: #667eea; margin-top: 0;">👤 Informations du Patient</h2>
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
    
    blood_pressure = st.number_input(
        "💓 Pression artérielle (mm Hg)", 
        min_value=0, max_value=200, value=70, step=1,
        help="Pression artérielle diastolique"
    )
    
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
    
    bmi = st.number_input(
        "⚖️ BMI", 
        min_value=0.0, max_value=70.0, value=25.0, step=0.1,
        help="Indice de masse corporelle (kg/m²)"
    )
    
    dpf = st.number_input(
        "🧬 Fonction de pedigree", 
        min_value=0.0, max_value=3.0, value=0.5, step=0.001,
        help="Fonction de pedigree du diabète"
    )
    
    age = st.number_input(
        "🎂 Âge (années)", 
        min_value=1, max_value=120, value=30, step=1,
        help="Âge du patient"
    )

# ===============================
# BOUTON DE PRÉDICTION (CENTRÉ ET STYLÉ)
# ===============================
st.markdown("<br>", unsafe_allow_html=True)
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_button = st.button("🔮 ANALYSER LE RISQUE", type="primary", use_container_width=True)

# ===============================
# TRAITEMENT DE LA PRÉDICTION
# ===============================
if predict_button:
    # Préparation des données
    input_data = {
        "Pregnancies": float(pregnancies),
        "Glucose": float(glucose),
        "BloodPressure": float(blood_pressure),
        "SkinThickness": float(skin_thickness),
        "Insulin": float(insulin),
        "BMI": float(bmi),
        "DiabetesPedigreeFunction": float(dpf),
        "Age": float(age)
    }
    
    try:
        # Appel à l'API avec animation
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
            
            # ===============================
            # AFFICHAGE DU RÉSULTAT (DESIGN INCROYABLE)
            # ===============================
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Déterminer le style selon le risque
            if result['prediction'] == 1:
                card_class = "result-card-danger"
                icon = "⚠️"
                status_text = "RISQUE ÉLEVÉ DE DIABÈTE"
                recommendation = "🏥 Consultez rapidement un professionnel de santé"
                progress_color = "linear-gradient(90deg, #ff6b6b, #ee5a6f)"
            else:
                card_class = "result-card-success"
                icon = "✅"
                status_text = "RISQUE FAIBLE - PAS DE DIABÈTE"
                recommendation = "💚 Continuez à maintenir un mode de vie sain"
                progress_color = "linear-gradient(90deg, #51cf66, #37b24d)"
            
            # Card de résultat
            st.markdown(f"""
            <div class="{card_class}">
                <h1 style="margin-top: 0; font-size: 2.5rem;">{icon} {status_text}</h1>
                <p style="font-size: 1.2rem; opacity: 0.9;">{recommendation}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Jauge de risque visuelle avec Plotly
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_gauge1, col_gauge2 = st.columns([2, 1])
            
            with col_gauge1:
                # Créer une jauge interactive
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
            
            # Détails techniques (expander)
            with st.expander("🔍 Voir les détails techniques"):
                st.json(result)
        
        else:
            st.error(f"❌ Erreur lors de la prédiction: {response.text}")
    
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Erreur de connexion à l'API: {str(e)}")
    except Exception as e:
        st.error(f"❌ Erreur inattendue: {str(e)}")

# ===============================
# SECTION FEEDBACK (DESIGN MODERNE)
# ===============================
st.markdown("<br><br>", unsafe_allow_html=True)

if 'last_prediction' in st.session_state:
    st.markdown("""
    <div class="card">
        <h2 style="color: #667eea; margin-top: 0;">💬 Feedback pour améliorer le modèle</h2>
        <p style="color: #64748b;">
            Connaissez-vous le diagnostic réel ? Aidez-nous à améliorer la précision du modèle 
            en fournissant un feedback. Le système apprend continuellement grâce à vos retours.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col_fb1, col_fb2, col_fb3 = st.columns([2, 2, 1])
    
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
                    
                    # Afficher les stats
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
        🏥 DiabetAI Pro v1.0 | Made with ❤️ using Streamlit & FastAPI | MLOps Pipeline
    </p>
</div>
""", unsafe_allow_html=True)
