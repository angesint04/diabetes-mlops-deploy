import pandas as pd
import pickle
import os
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier

# Définition des chemins selon ton architecture 
# os.path.dirname(__file__) permet de partir du dossier 'scripts'
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SCRIPTS_PATH = os.path.join(BASE_DIR, "scripts")
DATA_PATH = os.path.join(BASE_DIR, "data")
ARTIFACTS_PATH = os.path.join(BASE_DIR, "artifacts")

def run_transformation():
    # 1. Chargement des données brutes [cite: 45]
    raw_data_path = os.path.join(SCRIPTS_PATH, "diabetes.csv")
    
    # Lecture avec détection automatique (évite les erreurs de séparateur ; ou ,)
    try:
        df = pd.read_csv(raw_data_path, sep=None, engine='python')
        # Nettoyage des noms de colonnes pour éviter les espaces invisibles 
        df.columns = df.columns.str.strip()
    except Exception as e:
        print(f"❌ Erreur lors de la lecture du fichier : {e}")
        return

    # Vérification du nom de la colonne cible (Outcome pour le diabète)
    target_col = 'Outcome'
    if target_col not in df.columns:
        print(f"❌ Erreur : Colonne '{target_col}' introuvable.")
        print(f"Colonnes présentes : {df.columns.tolist()}")
        return

    # 2. Séparation Features (X) et Target (y)
    X = df.drop(columns=[target_col])
    y = df[target_col]

    # 3. Normalisation (Scaler) - Recommandé avant une PCA
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 4. Vectorisation via PCA (Modèle d'embedding demandé) [cite: 46, 47]
    # On réduit à 3 composantes pour l'exemple
    pca = PCA(n_components=8)
    X_pca = pca.fit_transform(X_scaled)
    
    # Création du fichier ref_data.csv avec le format imposé [cite: 47, 48]
    pca_cols = [f"PCA {i+1}" for i in range(X_pca.shape[1])]
    df_ref = pd.DataFrame(X_pca, columns=pca_cols)
    df_ref['target'] = y.values

    # 5. Entraînement du modèle de prédiction [cite: 49]
    model = RandomForestClassifier(random_state=42)
    model.fit(X_pca, y)

    # 6. Sauvegarde des fichiers dans les bons dossiers [cite: 49]
    
    # ref_data.csv dans le dossier data [cite: 45]
    df_ref.to_csv(os.path.join(DATA_PATH, "ref_data.csv"), index=False)
    
    # Objets pickle dans le dossier artifacts [cite: 49]
    with open(os.path.join(ARTIFACTS_PATH, "scaler.pickle"), "wb") as f:
        pickle.dump(scaler, f)
    with open(os.path.join(ARTIFACTS_PATH, "pca.pickle"), "wb") as f:
        pickle.dump(pca, f)
    with open(os.path.join(ARTIFACTS_PATH, "model.pickle"), "wb") as f:
        pickle.dump(model, f)

    print(f"✅ Succès ! Fichiers générés dans :")
    print(f" - {os.path.join(DATA_PATH, 'ref_data.csv')}")
    print(f" - {ARTIFACTS_PATH} (3 fichiers .pickle)")

if __name__ == "__main__":
    run_transformation()