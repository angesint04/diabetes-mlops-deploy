"""
Projet Evidently pour le monitoring du modèle de diabète
Génère des rapports sur le data drift et les performances du modèle
"""
import pandas as pd
import os
from evidently.ui.workspace.cloud import CloudWorkspace
from evidently.ui.dashboards import DashboardPanelPlot, DashboardPanelTestSuite, ReportFilter
from evidently.ui.dashboards import PanelValue, PlotType, CounterAgg
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, ClassificationPreset
from evidently.metrics import *
from evidently.test_suite import TestSuite
from evidently.tests import *

# ===============================
# CONFIGURATION
# ===============================
WORKSPACE_NAME = "diabetes_monitoring"
PROJECT_NAME = "Diabetes Prediction Monitoring"
PROJECT_DESCRIPTION = "Monitoring du modèle de prédiction de diabète avec data drift et métriques de classification"

# Chemins des données
REF_DATA_PATH = "/data/ref_data.csv"
PROD_DATA_PATH = "/data/prod_data.csv"

# ===============================
# CHARGEMENT DES DONNÉES
# ===============================
def load_data():
    """Charge les données de référence et de production"""
    print("📊 Chargement des données...")
    
    # Données de référence (obligatoires)
    if not os.path.exists(REF_DATA_PATH):
        raise FileNotFoundError(f"Fichier de référence introuvable: {REF_DATA_PATH}")
    
    reference_data = pd.read_csv(REF_DATA_PATH)
    print(f"✅ Données de référence chargées: {reference_data.shape}")
    
    # Données de production (optionnelles)
    if os.path.exists(PROD_DATA_PATH):
        production_data = pd.read_csv(PROD_DATA_PATH)
        print(f"✅ Données de production chargées: {production_data.shape}")
    else:
        print("⚠️  Aucune donnée de production trouvée, utilisation des données de référence")
        production_data = reference_data.sample(min(100, len(reference_data)))
    
    return reference_data, production_data


# ===============================
# CRÉATION DU WORKSPACE
# ===============================
def create_workspace():
    """Crée ou récupère le workspace Evidently"""
    print(f"🔧 Configuration du workspace: {WORKSPACE_NAME}")
    
    # Créer le workspace local
    from evidently.ui.workspace import Workspace
    
    workspace_path = "/workspace"
    os.makedirs(workspace_path, exist_ok=True)
    
    ws = Workspace.create(workspace_path)
    print(f"✅ Workspace créé: {workspace_path}")
    
    return ws


# ===============================
# CRÉATION DU PROJET
# ===============================
def create_project(ws, reference_data, production_data):
    """Crée le projet Evidently avec les rapports"""
    print(f"📝 Création du projet: {PROJECT_NAME}")
    
    # Créer le projet
    project = ws.create_project(PROJECT_NAME)
    project.description = PROJECT_DESCRIPTION
    project.save()
    
    print("✅ Projet créé")
    
    # ===============================
    # GÉNÉRATION DES RAPPORTS
    # ===============================
    
    # 1. Rapport de Data Drift
    print("📊 Génération du rapport de Data Drift...")
    data_drift_report = Report(metrics=[
        DataDriftPreset(),
    ])
    
    data_drift_report.run(
        reference_data=reference_data,
        current_data=production_data,
        column_mapping=None
    )
    
    ws.add_report(project.id, data_drift_report)
    print("✅ Rapport Data Drift ajouté")
    
    # 2. Rapport de Classification
    print("📊 Génération du rapport de Classification...")
    classification_report = Report(metrics=[
        ClassificationPreset(),
        ClassificationQualityMetric(),
        ClassificationClassBalance(),
        ClassificationConfusionMatrix(),
        ClassificationQualityByClass(),
    ])
    
    classification_report.run(
        reference_data=reference_data,
        current_data=production_data,
        column_mapping={
            'target': 'target',
            'prediction': 'prediction'
        }
    )
    
    ws.add_report(project.id, classification_report)
    print("✅ Rapport Classification ajouté")
    
    # 3. Rapport de Métriques Custom
    print("📊 Génération du rapport de Métriques Custom...")
    custom_report = Report(metrics=[
        ClassificationPrecisionByClass(),
        ClassificationRecallByClass(),
        ClassificationF1ByClass(),
        ClassificationBalancedAccuracy(),
    ])
    
    custom_report.run(
        reference_data=reference_data,
        current_data=production_data,
        column_mapping={
            'target': 'target',
            'prediction': 'prediction'
        }
    )
    
    ws.add_report(project.id, custom_report)
    print("✅ Rapport Métriques Custom ajouté")
    
    # 4. Test Suite pour les alertes
    print("📊 Génération de la Test Suite...")
    test_suite = TestSuite(tests=[
        TestAccuracyScore(gte=0.7),
        TestF1Score(gte=0.65),
        TestPrecisionScore(gte=0.65),
        TestRecallScore(gte=0.65),
        TestNumberOfDriftedColumns(lte=3),
    ])
    
    test_suite.run(
        reference_data=reference_data,
        current_data=production_data,
        column_mapping={
            'target': 'target',
            'prediction': 'prediction'
        }
    )
    
    ws.add_test_suite(project.id, test_suite)
    print("✅ Test Suite ajoutée")
    
    print(f"\n✨ Projet configuré avec succès!")
    print(f"   📊 {4} rapports générés")
    print(f"   🔍 Dashboard disponible sur http://localhost:8082")
    
    return project


# ===============================
# FONCTION PRINCIPALE
# ===============================
def main():
    """Fonction principale"""
    print("=" * 60)
    print("🚀 INITIALISATION DU MONITORING EVIDENTLY")
    print("=" * 60)
    
    try:
        # Charger les données
        reference_data, production_data = load_data()
        
        # Créer le workspace
        ws = create_workspace()
        
        # Créer le projet avec les rapports
        project = create_project(ws, reference_data, production_data)
        
        print("\n" + "=" * 60)
        print("✅ MONITORING CONFIGURÉ AVEC SUCCÈS")
        print("=" * 60)
        print("\n📍 Accédez au dashboard: http://localhost:8082")
        
    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


if __name__ == "__main__":
    main()
