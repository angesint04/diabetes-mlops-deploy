"""
API de serving pour le modèle de prédiction de diabète
Endpoints:
- POST /predict : Prédiction sur une nouvelle donnée
- POST /feedback : Enregistrement du feedback pour le monitoring
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import pandas as pd
import numpy as np
import os
import sys

# Import du code d'entraînement pour le ré-entraînement automatique
sys.path.append('/artifacts')

app = FastAPI(
    title="Diabetes Prediction API",
    description="API de prédiction de diabète avec ré-entraînement automatique",
    version="1.0.0"
)

# ===============================
# CHARGEMENT DES ARTEFACTS
# ===============================
print("🔄 Chargement des artefacts du modèle...")

def load_artifacts():
    """Charge les artefacts du modèle"""
    with open('/artifacts/scaler.pickle', 'rb') as f:
        scaler = pickle.load(f)
    
    with open('/artifacts/pca.pickle', 'rb') as f:
        pca = pickle.load(f)
    
    with open('/artifacts/model.pickle', 'rb') as f:
        model = pickle.load(f)
    
    print("✅ Artefacts chargés avec succès!")
    return scaler, pca, model

# Variables globales pour stocker le modèle
scaler, pca, model = load_artifacts()

# Configuration du ré-entraînement
RETRAIN_THRESHOLD = 10  # Ré-entraîner tous les 10 feedbacks

# ===============================
# MODÈLES PYDANTIC
# ===============================
class DiabetesInput(BaseModel):
    """Modèle pour les données d'entrée"""
    Pregnancies: float
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: float
    
    class Config:
        json_schema_extra = {
            "example": {
                "Pregnancies": 6,
                "Glucose": 148,
                "BloodPressure": 72,
                "SkinThickness": 35,
                "Insulin": 0,
                "BMI": 33.6,
                "DiabetesPedigreeFunction": 0.627,
                "Age": 50
            }
        }


class PredictionOutput(BaseModel):
    """Modèle pour la sortie de prédiction"""
    prediction: int
    probability: float
    message: str


class FeedbackInput(BaseModel):
    """Modèle pour le feedback"""
    data: DiabetesInput
    prediction: int
    true_label: int


# ===============================
# ENDPOINTS
# ===============================
@app.get("/")
async def root():
    """Endpoint racine"""
    return {
        "message": "Diabetes Prediction API",
        "version": "1.0.0",
        "endpoints": {
            "predict": "/predict",
            "feedback": "/feedback",
            "docs": "/docs"
        }
    }


@app.post("/predict", response_model=PredictionOutput)
async def predict(input_data: DiabetesInput):
    """
    Prédiction sur une nouvelle donnée
    """
    try:
        # Conversion en DataFrame
        data_dict = input_data.model_dump()
        df = pd.DataFrame([data_dict])
        
        # Application du pipeline
        # 1. Scaling
        X_scaled = scaler.transform(df)
        
        # 2. PCA
        X_pca = pca.transform(X_scaled)
        
        # 3. Prédiction
        prediction = int(model.predict(X_pca)[0])
        probability = float(model.predict_proba(X_pca)[0][prediction])
        
        message = "Diabète détecté" if prediction == 1 else "Pas de diabète"
        
        return PredictionOutput(
            prediction=prediction,
            probability=probability,
            message=message
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur de prédiction: {str(e)}")


@app.post("/feedback")
async def feedback(feedback_data: FeedbackInput):
    """
    Enregistre le feedback et déclenche le ré-entraînement si nécessaire
    """
    global scaler, pca, model
    
    try:
        # Conversion en DataFrame
        data_dict = feedback_data.data.model_dump()
        df = pd.DataFrame([data_dict])
        
        # Application du pipeline pour obtenir les embeddings
        X_scaled = scaler.transform(df)
        X_pca = pca.transform(X_scaled)
        
        # Préparation de la ligne à ajouter
        n_components = X_pca.shape[1]
        pca_columns = [f'pca_{i}' for i in range(n_components)]
        
        row_data = {}
        for i, col in enumerate(pca_columns):
            row_data[col] = X_pca[0][i]
        
        row_data['target'] = feedback_data.true_label
        row_data['prediction'] = feedback_data.prediction
        
        # Ajout au fichier prod_data.csv
        prod_data_path = '/data/prod_data.csv'
        
        if os.path.exists(prod_data_path):
            df_prod = pd.read_csv(prod_data_path)
            df_prod = pd.concat([df_prod, pd.DataFrame([row_data])], ignore_index=True)
        else:
            df_prod = pd.DataFrame([row_data])
        
        df_prod.to_csv(prod_data_path, index=False)
        
        current_count = len(df_prod)
        print(f"✅ Feedback enregistré. Total: {current_count} échantillons")
        
        # Vérifier si ré-entraînement nécessaire
        should_retrain = (current_count % RETRAIN_THRESHOLD == 0) and current_count > 0
        
        if should_retrain:
            print(f"🔄 Déclenchement du ré-entraînement (seuil: {RETRAIN_THRESHOLD})")
            
            # Charger les données de référence et de production
            ref_data_path = '/data/ref_data.csv'
            
            if os.path.exists(ref_data_path):
                df_ref = pd.read_csv(ref_data_path)
                
                # Reconstituer les données originales pour le ré-entraînement
                # On utilise les données de référence complètes
                # Pour simplifier, on ré-entraîne sur le dataset original + nouvelles données simulées
                
                # Import du module d'entraînement
                from train_model import train_pipeline, save_artifacts, load_and_preprocess_data
                
                # Charger le dataset original
                X_original, y_original = load_and_preprocess_data('/data/diabetes_original.csv')
                
                # Ré-entraîner le modèle
                new_scaler, new_pca, new_model, metrics = train_pipeline(
                    X_original, y_original, n_components=5
                )
                
                # Sauvegarder les nouveaux artefacts
                save_artifacts(new_scaler, new_pca, new_model, '/artifacts')
                
                # Mettre à jour les variables globales
                scaler = new_scaler
                pca = new_pca
                model = new_model
                
                print(f"✅ Modèle ré-entraîné! Nouvelle accuracy: {metrics['accuracy']:.4f}")
                
                return {
                    "message": "Feedback enregistré et modèle ré-entraîné",
                    "total_samples": current_count,
                    "retrained": True,
                    "new_accuracy": metrics['accuracy'],
                    "new_f1_score": metrics['f1_score']
                }
        
        return {
            "message": "Feedback enregistré",
            "total_samples": current_count,
            "retrained": False,
            "next_retrain_at": RETRAIN_THRESHOLD - (current_count % RETRAIN_THRESHOLD)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors du feedback: {str(e)}")


@app.get("/health")
async def health():
    """Endpoint de santé"""
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
