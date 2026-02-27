"""
Projet Evidently pour le monitoring du modèle de diabète
Génère des rapports sur le data drift et les performances du modèle
"""
import pandas as pd
import os
import numpy as np
from evidently.ui.workspace import Workspace
from evidently.ui.dashboards import DashboardPanelPlot, ReportFilter, PanelValue, PlotType
from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, ClassificationPreset
from evidently.metrics import *
from evidently.test_suite import TestSuite
from evidently.tests import *
from evidently.pipeline.column_mapping import ColumnMapping

# ===============================
# CONFIGURATION
# ===============================
WORKSPACE_PATH = "/app/workspace"
PROJECT_NAME = "Diabetes Prediction Monitoring"
PROJECT_DESCRIPTION = "Monitoring du modèle de prédiction de diabète (Data Drift & Classification)"

# Chemins des données (Volumes Docker)
REF_DATA_PATH = "/data/ref_data.csv"
PROD_DATA_PATH = "/data/prod_data.csv"

# ===============================
# CHARGEMENT DES DONNÉES
# ===============================
def load_data():
    """Charge les données de référence et de production"""
    print("📊 Chargement des données...")
    
    if not os.path.exists(REF_DATA_PATH):
        raise FileNotFoundError(f"Fichier de référence introuvable: {REF_DATA_PATH}")
    
    reference_data = pd.read_csv(REF_DATA_PATH)
    print(f"✅ Données de référence chargées: {reference_data.shape}")
    
    if os.path.exists(PROD_DATA_PATH):
        production_data = pd.read_csv(PROD_DATA_PATH)
        print(f"✅ Données de production chargées: {production_data.shape}")
    else:
        print("⚠️ Aucune donnée de production, simulation via échantillonnage")
        production_data = reference_data.sample(min(100, len(reference_data)))
    
    return reference_data, production_data

# ===============================
# CRÉATION DU PROJET ET DASHBOARD
# ===============================
def setup_monitoring(ws, reference_data, production_data):
    """Configure le projet, les rapports et le dashboard UI"""
    
    # 1. Récupérer ou créer le projet
    existing_projects = [p for p in ws.list_projects() if p.name == PROJECT_NAME]
    if existing_projects:
        project = existing_projects[0]
    else:
        project = ws.create_project(PROJECT_NAME)
        project.description = PROJECT_DESCRIPTION
    
    # 2. Configuration du Column Mapping (évite AttributeError: 'dict')
    column_mapping = ColumnMapping()
    column_mapping.target = 'target'
    column_mapping.prediction = 'prediction'
    
    # 3. Génération du Rapport de Data Drift
    print("📊 Génération du rapport de Data Drift...")
    data_drift_report = Report(metrics=[DataDriftPreset()])
    data_drift_report.run(reference_data=reference_data, current_data=production_data, column_mapping=column_mapping)
    ws.add_report(project.id, data_drift_report)
    
    # 4. Génération du Rapport de Classification
    print("📊 Génération du rapport de Classification...")
    classification_report = Report(metrics=[ClassificationPreset()])
    classification_report.run(reference_data=reference_data, current_data=production_data, column_mapping=column_mapping)
    ws.add_report(project.id, classification_report)
    
    # 5. Configuration du DASHBOARD (Pour que l'onglet Dashboard ne soit plus vide)
    print("🎨 Configuration des panels du Dashboard...")
    project.dashboard.add_panel(
        DashboardPanelPlot(
            title="Précision du modèle (Accuracy)",
            filter=ReportFilter(metadata_values={}, tag_values=[]),
            size=1,
            values=[
                PanelValue(metric_id="DatasetClassificationQualityMetric", field_path="accuracy", legend="Accuracy"),
            ],
            plot_type=PlotType.LINE,
        )
    )
    
    project.dashboard.add_panel(
        DashboardPanelPlot(
            title="Colonnes en Drift (Alerte)",
            filter=ReportFilter(metadata_values={}, tag_values=[]),
            size=1,
            values=[
                PanelValue(metric_id="DatasetDriftMetric", field_path="number_of_drifted_columns", legend="Nb Colonnes"),
            ],
            plot_type=PlotType.BAR,
        )
    )
    
    project.save()
    return project

# ===============================
# MAIN
# ===============================
def main():
    print("🚀 INITIALISATION DU MONITORING EVIDENTLY")
    try:
        # Charger les données
        ref, prod = load_data()
        
        # Initialiser le workspace
        if not os.path.exists(WORKSPACE_PATH):
            os.makedirs(WORKSPACE_PATH, exist_ok=True)
        ws = Workspace.create(WORKSPACE_PATH)
        
        # Configurer le projet
        setup_monitoring(ws, ref, prod)
        
        print("✅ MONITORING INITIALISÉ : Consultez http://localhost:8082")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        raise

if __name__ == "__main__":
    main()