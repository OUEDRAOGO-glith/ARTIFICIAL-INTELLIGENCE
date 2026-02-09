# 🔬 Semiconductor Intelligence Platform

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.54.0-FF4B4B.svg)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-009688.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Système intelligent de contrôle qualité pour la fabrication de semi-conducteurs** utilisant le Machine Learning pour détecter les défauts de production en temps réel.

## 📋 Table des Matières

- [À Propos](#-à-propos)
- [Fonctionnalités](#-fonctionnalités)
- [Architecture](#-architecture)
- [Performance du Modèle](#-performance-du-modèle)
- [Installation](#-installation)
- [Utilisation](#-utilisation)
- [Déploiement](#-déploiement)
- [API Documentation](#-api-documentation)
- [Structure du Projet](#-structure-du-projet)
- [Dépendances](#-dépendances)
- [Troubleshooting](#-troubleshooting)
- [Contribution](#-contribution)

---

## 🎯 À Propos

Ce projet analyse le dataset **SECOM** (SEmiCONductor Manufacturing) pour prédire les défauts dans la fabrication de semi-conducteurs. Le système combine :

- **Machine Learning** : Random Forest optimisé avec 98.98% de recall
- **Dashboard Interactif** : Monitoring en temps réel avec Streamlit
- **API REST** : Endpoints FastAPI pour intégration dans les systèmes industriels
- **Traitement Avancé** : Pipeline automatisé de prétraitement et feature selection

### 🎨 Captures d'écran

Le dashboard inclut :
- 📊 Visualisations interactives Plotly
- 🎛️ Contrôle des seuils de décision en temps réel
- 📈 Analyse de performance du modèle
- 🧪 Simulateur de stress test
- 📄 Export de rapports PDF

---

## ⚡ Fonctionnalités

### Dashboard Streamlit
- **Interface Premium** : Design moderne avec thème sombre personnalisé
- **Prédictions en Temps Réel** : Upload CSV ou saisie manuelle
- **Analyse de Distribution** : Visualisation des probabilités de défaut
- **Métriques de Performance** : Accuracy, Precision, Recall, F1-Score
- **Seuil Dynamique** : Ajustement interactif du threshold de décision
- **Export PDF** : Rapports de validation automatiques

### API FastAPI
- **Endpoints REST** : Prédictions batch et individuelles
- **Documentation Auto** : Swagger UI intégré (`/docs`)
- **Health Check** : Monitoring de l'état du modèle
- **Gestion d'Erreurs** : Validation et messages d'erreur détaillés
- **CORS Ready** : Configuration pour déploiement cross-origin

### Modèle ML
- **Algorithm** : Random Forest avec hyperparameter tuning
- **Features** : 104 capteurs sélectionnés automatiquement
- **Preprocessing** : Imputation, scaling, et encoding intégrés
- **Threshold Optimisé** : Maximisation du F1-Score

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   UTILISATEUR                           │
└────────────┬───────────────────────┬────────────────────┘
             │                       │
             ▼                       ▼
    ┌────────────────┐      ┌────────────────┐
    │   Dashboard    │      │   API REST     │
    │   Streamlit    │      │   FastAPI      │
    │  Port: 8501    │      │  Port: 8000    │
    └────────┬───────┘      └────────┬───────┘
             │                       │
             └───────────┬───────────┘
                         ▼
              ┌────────────────────┐
              │ Deployment Package │
              │   (.pkl bundle)    │
              ├────────────────────┤
              │ • Random Forest    │
              │ • Imputer          │
              │ • Scaler           │
              │ • Features List    │
              │ • Threshold        │
              └────────────────────┘
```

---

## 📊 Performance du Modèle

### Métriques Principales

| Métrique | Valeur | Description |
|----------|--------|-------------|
| **Accuracy** | 92.68% | Précision globale |
| **Precision** | 93.60% | Taux de vrais positifs |
| **Recall** | 98.98% | Détection des défauts |
| **F1-Score** | 96.19% | Moyenne harmonique |
| **AUC-ROC** | 0.96+ | Aire sous la courbe |

### Avantages du Modèle

✅ **Recall Élevé (98.98%)** : Capture 99% des défauts réels  
✅ **False Negatives Minimisés** : Critique pour la qualité industrielle  
✅ **Threshold Optimisé** : Équilibre entre précision et rappel  
✅ **Features Selection** : 104 capteurs sur 590 (réduction de 82%)  
✅ **Robuste** : Gestion des valeurs manquantes (50%+ missing data)

### Dataset SECOM

- **Source** : UCI Machine Learning Repository
- **Samples** : 1,567 observations
- **Features** : 590 capteurs de production
- **Target** : Binary (0=Good, 1=Defect)
- **Déséquilibre** : 93% Good / 7% Defect
- **Missing Data** : Jusqu'à 50% par feature

---

## 🚀 Installation

### Prérequis

- **Python** : 3.10 ou supérieur
- **pip** : Gestionnaire de paquets Python
- **Git** : Pour cloner le repository
- **RAM** : Minimum 4GB recommandé

### Installation Rapide

#### 1️⃣ Cloner le Repository

```powershell
git clone https://github.com/votre-username/semiconductor-ml.git
cd semiconductor-ml/Semiconducteur_ML_Project
```

#### 2️⃣ Créer un Environnement Virtuel

```powershell
# Windows PowerShell
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3️⃣ Installer les Dépendances

```powershell
pip install -r requirements.txt
```

**Contenu de requirements.txt** :
```
pandas
numpy
matplotlib
seaborn
scikit-learn
xgboost
lightgbm
fastapi
uvicorn
streamlit
joblib
python-multipart
fpdf2
plotly
```

#### 4️⃣ Vérifier l'Installation

```powershell
python -c "import streamlit; import fastapi; print('✅ Installation réussie!')"
```

---

## 💻 Utilisation

### Option 1 : Dashboard Streamlit (Recommandé pour Analyse)

#### Méthode A : Fichier Batch (Windows)

Double-cliquez sur `start_dashboard.bat` ou exécutez :

```powershell
.\start_dashboard.bat
```

#### Méthode B : Commande Directe

```powershell
streamlit run dashboard_final.py
```

**Accès** : Ouvrez votre navigateur à [http://localhost:8501](http://localhost:8501)

#### Fonctionnalités du Dashboard

1. **📤 Upload de Données** :
   - Glissez-déposez un fichier CSV
   - Format : Colonnes de capteurs (automatiquement alignées)
   - Exemple : `test_lot_production.csv`

2. **🎯 Prédiction** :
   - Cliquez sur "🚀 Lancer la Prédiction"
   - Visualisez les résultats en temps réel
   - Téléchargez le rapport en CSV

3. **⚙️ Ajustement du Seuil** :
   - Sidebar → "Custom Threshold"
   - Slider : 0.1 à 0.9
   - Impact sur Precision/Recall en temps réel

4. **📊 Analyse de Distribution** :
   - Histogramme des probabilités
   - Séparation Good/Defect
   - Statistiques descriptives

---

### Option 2 : API FastAPI (Recommandé pour Production)

#### Démarrer l'API

```powershell
uvicorn src.api:app --reload --host 0.0.0.0 --port 8000
```

**Options** :
- `--reload` : Hot reload pour développement
- `--host 0.0.0.0` : Accessible depuis le réseau
- `--port 8000` : Port personnalisé

#### Accès

- **Homepage** : [http://localhost:8000](http://localhost:8000)
- **Documentation Interactive** : [http://localhost:8000/docs](http://localhost:8000/docs)
- **Redoc** : [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## 🌐 Déploiement

### Déploiement Local (Production-Like)

#### Configuration pour Performance

```powershell
# Utiliser Gunicorn (Linux/Mac) ou Waitress (Windows)
pip install gunicorn  # Linux/Mac
pip install waitress  # Windows

# Linux/Mac
gunicorn src.api:app --workers 4 --bind 0.0.0.0:8000 --worker-class uvicorn.workers.UvicornWorker

# Windows
waitress-serve --port=8000 --call src.api:app
```

### Déploiement Cloud

#### Heroku

1. Créer `Procfile` :
```
web: uvicorn src.api:app --host 0.0.0.0 --port $PORT
```

2. Déployer :
```bash
heroku create semiconductor-ml-api
git push heroku main
```

#### AWS EC2

```bash
# 1. Installer Python et dépendances sur EC2
sudo apt update
sudo apt install python3.10 python3-pip

# 2. Cloner le repo
git clone <votre-repo>
cd Semiconducteur_ML_Project

# 3. Installer les dépendances
pip3 install -r requirements.txt

# 4. Lancer avec nohup
nohup uvicorn src.api:app --host 0.0.0.0 --port 8000 &
```

#### Docker

Créer `Dockerfile` :

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "src.api:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build et Run :

```bash
docker build -t semiconductor-ml .
docker run -p 8000:8000 semiconductor-ml
```

#### Render.com (Gratuit)

1. Créer `render.yaml` :
```yaml
services:
  - type: web
    name: semiconductor-api
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn src.api:app --host 0.0.0.0 --port $PORT
```

2. Connecter votre repo GitHub à Render

### Variables d'Environnement

Pour production, créer `.env` :

```env
MODEL_PATH=deployment_package.pkl
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=info
ENVIRONMENT=production
```

---

## 📡 API Documentation

### Endpoints

#### **GET /** - Homepage
```bash
curl http://localhost:8000/
```

Retourne : Page HTML d'accueil avec informations du modèle

---

#### **GET /health** - Health Check

```bash
curl http://localhost:8000/health
```

**Réponse** :
```json
{
  "status": "healthy",
  "model": "Random Forest Optimisé",
  "features": 104,
  "threshold": 0.47,
  "version": "1.0.0"
}
```

---

#### **POST /predict** - Prédiction

##### Requête Minimale

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "samples": [
      {
        "sensor_1": 0.5,
        "sensor_2": -1.2,
        "sensor_3": 2.1,
        ...
      }
    ]
  }'
```

##### Requête avec Threshold Personnalisé

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "samples": [...],
    "threshold": 0.6
  }'
```

##### Réponse

```json
{
  "success": true,
  "predictions": [
    {
      "product_id": 0,
      "defect_probability": 0.23,
      "prediction": 0,
      "quality": "GOOD",
      "confidence": 0.77,
      "threshold_used": 0.47
    }
  ],
  "statistics": {
    "total_samples": 1,
    "defect_count": 0,
    "good_count": 1,
    "defect_rate": 0.0,
    "mean_probability": 0.23
  },
  "threshold_used": 0.47
}
```

---

### Code Exemples

#### Python avec `requests`

```python
import requests
import pandas as pd

# Charger vos données
df = pd.read_csv("test_lot_production.csv")

# Préparer la requête
payload = {
    "samples": df.to_dict(orient='records'),
    "threshold": 0.5
}

# Faire la prédiction
response = requests.post(
    "http://localhost:8000/predict",
    json=payload
)

results = response.json()
print(f"Défauts détectés : {results['statistics']['defect_count']}")
```

#### JavaScript (Node.js)

```javascript
const axios = require('axios');

const data = {
  samples: [
    { sensor_1: 0.5, sensor_2: -1.2, /* ... */ }
  ]
};

axios.post('http://localhost:8000/predict', data)
  .then(response => {
    console.log('Résultats:', response.data);
  })
  .catch(error => {
    console.error('Erreur:', error.message);
  });
```

#### cURL (Bash)

```bash
# Depuis un fichier CSV
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @test_payload.json
```

---

## 📁 Structure du Projet

```
Semiconducteur_ML_Project/
│
├── 📄 README.md                    # Ce fichier
├── 📄 requirements.txt             # Dépendances Python
├── 🚀 start_dashboard.bat          # Lanceur Windows
├── 🎨 dashboard_final.py           # Dashboard Streamlit Premium
├── 📦 deployment_package.pkl       # Bundle Modèle + Preprocessing
│
├── 📊 data/
│   ├── raw/
│   │   └── uci-secom.csv          # Dataset original
│   └── processed/
│       ├── train_balanced.csv     # Données d'entraînement
│       ├── test.csv               # Données de test
│       └── preprocessing_models/
│           ├── imputer.pkl        # Imputer entraîné
│           ├── scaler.pkl         # StandardScaler
│           └── selected_features.pkl # Liste des features
│
├── 🤖 models/
│   ├── best_random_forest_model.pkl      # Modèle optimisé
│   └── original_random_forest_model.pkl  # Modèle baseline
│
├── 💻 src/
│   ├── __init__.py
│   ├── 🌐 api.py                  # API FastAPI
│   ├── 🎨 dashboard.py            # Dashboard alternatif
│   ├── 🧪 test_api.py             # Tests API
│   ├── 🔧 preprocessing.py        # Pipeline de prétraitement
│   ├── 🎓 train.py                # Entraînement du modèle
│   ├── 📊 evaluate.py             # Évaluation du modèle
│   ├── 🔍 analysis.py             # Analyse exploratoire
│   └── 🛠️ utils.py                # Fonctions utilitaires
│
├── 📓 notebooks/
│   ├── 01_data_preprocessing.ipynb       # Étape 1 : Nettoyage
│   ├── 02_exploratory_analysis.ipynb     # Étape 2 : EDA
│   └── 03_model_training_eval.ipynb      # Étape 3 : Training
│
├── 📈 reports/
│   ├── final_report.md            # Rapport final
│   └── figures/                   # Graphiques sauvegardés
│
└── 🧪 scripts/
    └── test_load_model.py         # Test de chargement modèle
```

---

## 📦 Dépendances

### Core ML & Data Science

| Package | Version | Usage |
|---------|---------|-------|
| `pandas` | Latest | Manipulation de données |
| `numpy` | Latest | Calculs numériques |
| `scikit-learn` | Latest | ML algorithms et preprocessing |
| `xgboost` | Latest | Gradient boosting (optionnel) |
| `lightgbm` | Latest | Gradient boosting (optionnel) |
| `joblib` | Latest | Sérialisation de modèles |

### Web & API

| Package | Version | Usage |
|---------|---------|-------|
| `fastapi` | Latest | Framework API REST |
| `uvicorn` | Latest | ASGI server |
| `streamlit` | 1.54.0 | Dashboard interactif |
| `python-multipart` | Latest | Upload de fichiers |

### Visualisation

| Package | Version | Usage |
|---------|---------|-------|
| `matplotlib` | Latest | Graphiques statiques |
| `seaborn` | Latest | Visualisations statistiques |
| `plotly` | Latest | Graphiques interactifs |
| `fpdf2` | Latest | Génération de PDF |

---

## 🔧 Troubleshooting

### Problème : ModuleNotFoundError

**Erreur** :
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution** :
```powershell
# Vérifier que l'environnement virtuel est activé
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Réinstaller les dépendances
pip install -r requirements.txt
```

---

### Problème : FileNotFoundError pour deployment_package.pkl

**Erreur** :
```
FileNotFoundError: deployment_package.pkl not found
```

**Solution** :
```powershell
# Vérifier la présence du fichier
ls deployment_package.pkl

# Si manquant, le fichier doit être dans :
# - Racine du projet : Semiconducteur_ML_Project/
# - Ou dans notebooks/ ou deployment/

# Copier si nécessaire
cp notebooks/deployment_package.pkl .
```

---

### Problème : Port 8501 déjà utilisé

**Erreur** :
```
OSError: [Errno 48] Address already in use
```

**Solution** :
```powershell
# Option 1 : Utiliser un autre port
streamlit run dashboard_final.py --server.port 8502

# Option 2 : Tuer le processus (Windows)
netstat -ano | findstr :8501
taskkill /PID <process_id> /F

# Option 2 : Tuer le processus (Linux/Mac)
lsof -ti:8501 | xargs kill -9
```

---

### Problème : API ne démarre pas

**Erreur** :
```
ModuleNotFoundError: No module named 'src'
```

**Solution** :
```powershell
# Lancer depuis la racine du projet
cd Semiconducteur_ML_Project

# Utiliser le module path complet
python -m uvicorn src.api:app --reload

# Ou avec PYTHONPATH
set PYTHONPATH=%CD%  # Windows
export PYTHONPATH=$(pwd)  # Linux/Mac
uvicorn src.api:app --reload
```

---

### Problème : Prédictions incohérentes

**Cause** : Features manquantes ou mal ordonnées

**Solution** :
```python
import joblib

# Charger le package pour voir les features attendues
pkg = joblib.load('deployment_package.pkl')
expected_features = pkg['selected_features']

print(f"Features attendues ({len(expected_features)}) :")
print(expected_features[:10])  # Afficher les 10 premières

# Aligner vos données
df_aligned = df[expected_features]
```

---

### Problème : Dashboard lent

**Optimisations** :

```python
# Dans dashboard_final.py, utiliser le cache Streamlit
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

@st.cache_resource
def load_model():
    return joblib.load('deployment_package.pkl')
```

---

## 🤝 Contribution

### Workflow de Développement

1. **Fork** le repository
2. **Créer une branche** : `git checkout -b feature/amelioration`
3. **Commit** : `git commit -m "feat: ajout nouvelle fonctionnalité"`
4. **Push** : `git push origin feature/amelioration`
5. **Pull Request** vers `main`

### Conventions de Code

- **Python** : PEP 8
- **Docstrings** : Google Style
- **Type Hints** : Activés
- **Linting** : `flake8`, `black`
- **Testing** : `pytest`

### Roadmap

- [ ] Ajout de tests unitaires (pytest)
- [ ] CI/CD avec GitHub Actions
- [ ] Dashboard mobile-responsive
- [ ] Support de modèles multiples (XGBoost, LightGBM)
- [ ] Intégration base de données (PostgreSQL)
- [ ] Système de logging avancé
- [ ] Monitoring avec Prometheus/Grafana
- [ ] Authentication API (OAuth2/JWT)

---

## 📄 License

Ce projet est sous licence **MIT**. Voir [LICENSE](LICENSE) pour plus de détails.

---

## 👥 Auteurs

- **Équipe Data Science** - Développement initial
- **Contributeurs** - Voir [CONTRIBUTORS.md](CONTRIBUTORS.md)

---

## 🙏 Remerciements

- **UCI Machine Learning Repository** pour le dataset SECOM
- **Streamlit** pour le framework de dashboard
- **FastAPI** pour le framework API
- **Scikit-learn** pour les outils ML

---

## 📞 Support

- **Documentation** : [Lien vers wiki]
- **Issues** : [GitHub Issues](https://github.com/votre-repo/issues)
- **Email** : support@semiconductor-ml.com

---

<div align="center">

**⭐ Si ce projet vous est utile, n'hésitez pas à le star ! ⭐**

Made with ❤️ by the Semiconductor Intelligence Team

</div>
