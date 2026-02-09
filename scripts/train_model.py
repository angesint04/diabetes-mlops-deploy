"""
Script factorisé pour l'entraînement du modèle de prédiction de diabète
Ce script peut être appelé depuis différents endroits du projet
"""
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report
import os


def load_and_preprocess_data(filepath):
    """
    Charge et prétraite les données brutes
    """
    df = pd.read_csv(filepath)
    
    # Séparation features et target
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    
    return X, y


def train_pipeline(X, y, n_components=5, random_state=42):
    """
    Entraîne le pipeline complet : Scaler -> PCA -> RandomForest
    
    Returns:
        scaler, pca, model, metrics
    """
    print("🔄 Début de l'entraînement du pipeline...")
    
    # Split train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state, stratify=y
    )
    
    # 1. Normalisation
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 2. Réduction de dimension avec PCA
    pca = PCA(n_components=n_components)
    X_train_pca = pca.fit_transform(X_train_scaled)
    X_test_pca = pca.transform(X_test_scaled)
    
    print(f"📊 Variance expliquée par PCA: {pca.explained_variance_ratio_.sum():.2%}")
    
    # 3. Entraînement du modèle
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=random_state,
        class_weight='balanced'
    )
    model.fit(X_train_pca, y_train)
    
    # 4. Évaluation
    y_pred = model.predict(X_test_pca)
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"✅ Accuracy: {accuracy:.4f}")
    print(f"✅ F1-Score: {f1:.4f}")
    print("\n📋 Classification Report:")
    print(classification_report(y_test, y_pred))
    
    metrics = {
        'accuracy': accuracy,
        'f1_score': f1
    }
    
    return scaler, pca, model, metrics


def save_artifacts(scaler, pca, model, artifacts_dir='../artifacts'):
    """
    Sauvegarde les artefacts du modèle
    """
    os.makedirs(artifacts_dir, exist_ok=True)
    
    with open(f'{artifacts_dir}/scaler.pickle', 'wb') as f:
        pickle.dump(scaler, f)
    
    with open(f'{artifacts_dir}/pca.pickle', 'wb') as f:
        pickle.dump(pca, f)
    
    with open(f'{artifacts_dir}/model.pickle', 'wb') as f:
        pickle.dump(model, f)
    
    print(f"💾 Artefacts sauvegardés dans {artifacts_dir}")


def create_ref_data(X, y, scaler, pca, model, output_path='../data/ref_data.csv'):
    """
    Crée le fichier ref_data.csv avec les embeddings PCA
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Transformation complète
    X_scaled = scaler.transform(X)
    X_pca = pca.transform(X_scaled)
    predictions = model.predict(X_pca)
    
    # Créer le DataFrame avec les colonnes PCA
    n_components = X_pca.shape[1]
    pca_columns = [f'pca_{i}' for i in range(n_components)]
    
    df_ref = pd.DataFrame(X_pca, columns=pca_columns)
    df_ref['target'] = y.values
    df_ref['prediction'] = predictions
    
    df_ref.to_csv(output_path, index=False)
    print(f"💾 Fichier ref_data.csv créé: {output_path}")
    print(f"   Shape: {df_ref.shape}")
    print(f"   Colonnes: {list(df_ref.columns)}")
    
    return df_ref


def train_and_save_full_pipeline(data_filepath, artifacts_dir='../artifacts', 
                                   data_dir='../data', n_components=5):
    """
    Fonction complète qui entraîne et sauvegarde tout
    Utilisée pour l'entraînement initial et le ré-entraînement
    """
    print("=" * 60)
    print("🚀 ENTRAÎNEMENT DU PIPELINE COMPLET")
    print("=" * 60)
    
    # Chargement des données
    X, y = load_and_preprocess_data(data_filepath)
    print(f"📊 Données chargées: {X.shape[0]} échantillons, {X.shape[1]} features")
    
    # Entraînement
    scaler, pca, model, metrics = train_pipeline(X, y, n_components=n_components)
    
    # Sauvegarde des artefacts
    save_artifacts(scaler, pca, model, artifacts_dir)
    
    # Création du fichier de référence
    create_ref_data(X, y, scaler, pca, model, f'{data_dir}/ref_data.csv')
    
    print("=" * 60)
    print("✅ PIPELINE COMPLET ENTRAÎNÉ ET SAUVEGARDÉ")
    print("=" * 60)
    
    return scaler, pca, model, metrics


if __name__ == '__main__':
    # Entraînement initial
    train_and_save_full_pipeline(
        data_filepath='diabetes.csv',
        artifacts_dir='../artifacts',
        data_dir='../data',
        n_components=5
    )
