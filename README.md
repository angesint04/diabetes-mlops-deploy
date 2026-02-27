# DiabetAI Pro

Systeme MLOps de prediction du risque de diabete base sur l'intelligence artificielle.

**Matiere** : Concepts, fonctionnements et technologies de l'IA  
**Enseignant** : Haytham Elghazel  
**Auteurs** : Ange Sintondji, Malick Mao  
**Formation** : M1 Data Engineering

---

## Presentation

DiabetAI Pro est une application de prediction du risque de diabete de type 2. Elle s'appuie sur le dataset **Pima Indians Diabetes** (768 observations, 8 variables cliniques) pour entrainer un modele de classification (Random Forest) capable d'estimer la probabilite qu'un patient soit diabetique.

Le projet integre une **pipeline MLOps complete** :

- Preprocessing automatise (StandardScaler + PCA 5 composantes)
- Serving du modele via API REST (FastAPI)
- Interface utilisateur interactive (Streamlit)
- Systeme de feedback pour le re-entrainement continu
- Monitoring des performances et du data drift (Evidently AI)

---

## Architecture

```
                                    Docker Compose
  +-----------------------------------------------------------------+
  |                                                                 |
  |   +-------------+     +-------------+     +--------------+     |
  |   |  Streamlit  | --> |   FastAPI    | --> |   Modele ML  |     |
  |   |  (Port 8081)|     |  (Port 8080) |     | RF + PCA     |     |
  |   +-------------+     +------+------+     +--------------+     |
  |         |                     |                                 |
  |         v                     v                                 |
  |   +-------------+     +-------------+                          |
  |   |  Feedback   | --> | Re-training |                          |
  |   | (prod_data) |     | automatique |                          |
  |   +-------------+     +-------------+                          |
  |                               |                                 |
  |                               v                                 |
  |                        +--------------+                         |
  |                        | Evidently AI |                         |
  |                        | (Port 8082)  |                         |
  |                        +--------------+                         |
  |                                                                 |
  +-----------------------------------------------------------------+
```

### Services

| Service | Technologie | Port | Role |
|---------|------------|------|------|
| **Frontend** | Streamlit | 8081 | Interface utilisateur, saisie patient, visualisation |
| **Backend** | FastAPI + Uvicorn | 8080 | API REST, prediction, feedback, re-entrainement |
| **Monitoring** | Evidently AI | 8082 | Data drift, classification report, dashboard |

---

## Dataset & Features

**Source** : Pima Indians Diabetes Database (National Institute of Diabetes and Digestive and Kidney Diseases)

| # | Feature | Description | Plage normale |
|---|---------|-------------|---------------|
| 1 | Pregnancies | Nombre de grossesses | 0 - 17 |
| 2 | Glucose | Concentration plasmatique a jeun (mg/dL) | 70 - 140 |
| 3 | BloodPressure | Pression arterielle diastolique (mm Hg) | 60 - 90 |
| 4 | SkinThickness | Epaisseur du pli cutane du triceps (mm) | 10 - 50 |
| 5 | Insulin | Insuline serique 2h apres glucose (uU/mL) | 16 - 166 |
| 6 | BMI | Indice de masse corporelle (kg/m2) | 18.5 - 25 |
| 7 | DiabetesPedigreeFunction | Score d'heredite genetique | 0.08 - 2.42 |
| 8 | Age | Age du patient (annees) | 21 - 81 |

---

## Preprocessing

1. **StandardScaler** : Normalisation des 8 features pour avoir une moyenne de 0 et un ecart-type de 1
2. **PCA (5 composantes)** : Reduction de dimensionnalite, 89% de la variance conservee
   - PCA_0 (32%) : Profil metabolique (Glucose, BMI, Age, Insulin)
   - PCA_1 (22%) : Facteur demographique (Age, Pregnancies, BloodPressure)
   - PCA_2 (16%) : Profil cardiovasculaire (BloodPressure, SkinThickness)
   - PCA_3 (11%) : Facteur genetique (Pedigree Function, Insulin)
   - PCA_4 (8%) : Variations residuelles
3. **Artefacts serialises** : `scaler.pickle`, `pca.pickle`, `model.pickle`

---

## Systeme de seuils de risque

L'application utilise 4 niveaux de gravite bases sur la probabilite retournee par le modele :

| Niveau | Probabilite | Couleur | Action | Orientation |
|--------|------------|---------|--------|-------------|
| Risque faible | 0% - 29% | Vert | Encouragement | Conseils de vie saine (alimentation, sport, sommeil) |
| Risque modere faible | 30% - 49% | Bleu | Surveillance | Ajustements du mode de vie, bilan sanguin annuel |
| Risque modere eleve | 50% - 69% | Orange | Consultation | Lien Doctolib vers medecin generaliste |
| Risque eleve | 70% - 100% | Rouge | Urgence | Liens Doctolib endocrinologue + diabetologue, SAMU, SOS Medecins |

> Ces seuils sont definis a titre indicatif. Le modele fournit une estimation probabiliste et ne remplace en aucun cas un diagnostic medical.

---

## Endpoints API

| Methode | Route | Description |
|---------|-------|-------------|
| `POST` | `/predict` | Envoyer les 8 features, retourne `prediction` (0/1) et `probability` (float) |
| `POST` | `/feedback` | Envoyer le vrai label pour alimenter le re-entrainement automatique |
| `GET` | `/health` | Verifier que l'API et le modele sont operationnels |

### Exemple de requete

```bash
curl -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Pregnancies": 5,
    "Glucose": 160,
    "BloodPressure": 88,
    "SkinThickness": 36,
    "Insulin": 190,
    "BMI": 33.2,
    "DiabetesPedigreeFunction": 0.63,
    "Age": 46
  }'
```

### Reponse

```json
{
  "prediction": 1,
  "probability": 0.62
}
```

---

## Exemples de test

### Profil sain (risque faible, < 30%)

| Pregnancies | Glucose | BloodPressure | SkinThickness | Insulin | BMI | Pedigree | Age |
|:-----------:|:-------:|:------------:|:------------:|:-------:|:---:|:--------:|:---:|
| 1 | 85 | 66 | 26 | 70 | 23.5 | 0.25 | 24 |

### Quelques signaux (risque modere faible, 30-50%)

| Pregnancies | Glucose | BloodPressure | SkinThickness | Insulin | BMI | Pedigree | Age |
|:-----------:|:-------:|:------------:|:------------:|:-------:|:---:|:--------:|:---:|
| 3 | 125 | 72 | 30 | 105 | 28.5 | 0.42 | 37 |

### Consultation recommandee (risque modere eleve, 50-70%)

| Pregnancies | Glucose | BloodPressure | SkinThickness | Insulin | BMI | Pedigree | Age |
|:-----------:|:-------:|:------------:|:------------:|:-------:|:---:|:--------:|:---:|
| 5 | 160 | 88 | 36 | 190 | 33.2 | 0.63 | 46 |

### Urgence medicale (risque eleve, > 70%)

| Pregnancies | Glucose | BloodPressure | SkinThickness | Insulin | BMI | Pedigree | Age |
|:-----------:|:-------:|:------------:|:------------:|:-------:|:---:|:--------:|:---:|
| 8 | 195 | 96 | 42 | 260 | 38.5 | 1.18 | 55 |

---

## Monitoring (Evidently AI)

Le service Evidently genere automatiquement :

- **Data Drift Report** : detecte les changements de distribution entre les donnees de reference et les donnees de production
- **Classification Report** : accuracy, precision, recall, F1-score du modele sur les donnees reelles
- **Dashboard interactif** : panels pour l'accuracy et le nombre de colonnes en drift

Le re-entrainement est declenche automatiquement apres un nombre k de feedbacks recus.

---

## Installation & Lancement

### Pre-requis

- Docker & Docker Compose
- Python 3.9+

### Lancement avec Docker Compose

```bash
docker-compose up --build
```

Les services seront disponibles sur :

- Frontend Streamlit : http://localhost:8081
- API FastAPI : http://localhost:8080
- Monitoring Evidently : http://localhost:8082

### Lancement du frontend seul (developpement)

```bash
pip install streamlit requests plotly
streamlit run app.py
```

---

## Structure du projet

```
DiabetAI-Pro/
├── app.py                  # Frontend Streamlit (interface complete)
├── serving-api/            # Backend FastAPI
│   ├── main.py             # API REST (predict, feedback, health)
│   ├── scaler.pickle       # StandardScaler serialise
│   ├── pca.pickle          # PCA serialise
│   └── model.pickle        # Random Forest serialise
├── evidently-monitoring/   # Monitoring Evidently AI
│   └── query.py            # Generation des rapports drift + classification
├── data/
│   ├── ref_data.csv        # Donnees de reference (train)
│   └── prod_data.csv       # Donnees de production (feedbacks)
├── docker-compose.yml      # Orchestration des 3 conteneurs
├── Dockerfile.*            # Dockerfiles pour chaque service
└── README.md
```

---

## Limites & Perspectives

### Limites

- **Dataset restreint** : 768 observations, uniquement des femmes Pima (amerindiennes) — biais demographique potentiel
- **Generalisation** : le modele peut ne pas generaliser a d'autres populations sans re-entrainement

### Perspectives

- Integrer des datasets plus larges et diversifies (multi-ethniques)
- Tester des modeles plus performants (XGBoost, LightGBM, reseaux de neurones)
- Ajouter des features supplementaires (HbA1c, cholesterol, activite physique)
- Integration HL7/FHIR pour interoperabilite avec les systemes hospitaliers
- Application mobile pour le suivi patient en continu

---

## Auteurs

- **Ange Sintondji** — M1 Data Engineering
- **Malick Mao** — M1 Data Engineering

**Encadrant** : Haytham Elghazel

---

*DiabetAI Pro v2.5 — Ce systeme fournit une estimation probabiliste et ne remplace en aucun cas un diagnostic medical professionnel.*