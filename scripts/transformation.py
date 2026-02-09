"""
Script de transformation et d'entraînement initial
À exécuter une fois pour créer les artefacts et ref_data.csv
"""
from train_model import train_and_save_full_pipeline

if __name__ == '__main__':
    print("🎯 Début de la transformation et de l'entraînement initial...")
    
    # Entraînement complet du pipeline
    scaler, pca, model, metrics = train_and_save_full_pipeline(
        data_filepath='diabetes.csv',
        artifacts_dir='../artifacts',
        data_dir='../data',
        n_components=5  # 5 composantes PCA
    )
    
    print("\n✨ Transformation terminée avec succès!")
    print(f"   📈 Accuracy: {metrics['accuracy']:.4f}")
    print(f"   📈 F1-Score: {metrics['f1_score']:.4f}")
