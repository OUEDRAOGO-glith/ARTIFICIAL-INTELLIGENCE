# 🚀 Guide de Déploiement Rapide

Ce guide vous permet de déployer l'API et le Dashboard en production en quelques minutes.

---

## 📋 Checklist Pré-déploiement

- [ ] Python 3.10+ installé
- [ ] `deployment_package.pkl` présent dans le projet
- [ ] Dépendances testées localement
- [ ] Variables d'environnement configurées
- [ ] Tests API réussis (`python src/test_api.py`)

---

## 🎯 Options de Déploiement

### Option 1 : Render.com (⭐ Recommandé - Gratuit)

**Avantages** : Free tier généreux, SSL automatique, déploiement Git push

#### Étapes

1. **Créer un compte** sur [render.com](https://render.com)

2. **Connecter votre repository GitHub**

3. **Créer un nouveau Web Service**
   - Type : Web Service
   - Environment : Python
   - Build Command : `pip install -r requirements.txt`
   - Start Command : `uvicorn src.api:app --host 0.0.0.0 --port $PORT`

4. **Variables d'environnement** (optionnelles)
   ```
   ENVIRONMENT=production
   LOG_LEVEL=info
   ```

5. **Déployer** : Render construit et déploie automatiquement

**URL** : `https://semiconductor-ml-api.onrender.com`

**Note** : Le free tier s'endort après 15min d'inactivité (premier appel = 30s de réveil)

---

### Option 2 : Docker Local/VPS

**Avantages** : Contrôle total, portable, reproductible

#### Build l'image

```bash
docker build -t semiconductor-ml:latest .
```

#### Run le container

```bash
docker run -d \
  --name semiconductor-api \
  -p 8000:8000 \
  -e ENVIRONMENT=production \
  --restart unless-stopped \
  semiconductor-ml:latest
```

#### Vérifier

```bash
curl http://localhost:8000/health
```

#### Docker Compose (optionnel)

Créer `docker-compose.yml` :

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  dashboard:
    build: .
    command: streamlit run dashboard_final.py --server.port 8501
    ports:
      - "8501:8501"
    restart: unless-stopped
```

Lancer :

```bash
docker-compose up -d
```

---

### Option 3 : AWS EC2

**Avantages** : Scalable, intégration AWS complète

#### 1. Lancer une instance EC2

- AMI : Ubuntu 22.04 LTS
- Instance Type : t2.micro (free tier) ou t2.small
- Security Group : Ouvrir ports 22, 8000, 8501

#### 2. Se connecter via SSH

```bash
ssh -i "votre-cle.pem" ubuntu@<IP-PUBLIQUE>
```

#### 3. Installer les dépendances

```bash
# Mettre à jour le système
sudo apt update && sudo apt upgrade -y

# Installer Python 3.10
sudo apt install python3.10 python3-pip git -y

# Cloner le projet
git clone <votre-repo>
cd Semiconducteur_ML_Project

# Installer les dépendances
pip3 install -r requirements.txt
```

#### 4. Lancer l'API en arrière-plan

```bash
# Avec nohup
nohup uvicorn src.api:app --host 0.0.0.0 --port 8000 > api.log 2>&1 &

# Ou avec systemd (recommandé)
sudo nano /etc/systemd/system/semiconductor-api.service
```

Contenu du service :

```ini
[Unit]
Description=Semiconductor ML API
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/Semiconducteur_ML_Project
ExecStart=/usr/bin/python3 -m uvicorn src.api:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Activer :

```bash
sudo systemctl daemon-reload
sudo systemctl enable semiconductor-api
sudo systemctl start semiconductor-api
sudo systemctl status semiconductor-api
```

#### 5. Configurer Nginx (optionnel - HTTPS)

```bash
sudo apt install nginx certbot python3-certbot-nginx -y
```

Créer `/etc/nginx/sites-available/semiconductor` :

```nginx
server {
    listen 80;
    server_name votre-domaine.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Activer :

```bash
sudo ln -s /etc/nginx/sites-available/semiconductor /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# SSL avec Let's Encrypt
sudo certbot --nginx -d votre-domaine.com
```

---

### Option 4 : Heroku

**Avantages** : Déploiement ultra-simple, Git push deploy

#### 1. Créer `Procfile`

```
web: uvicorn src.api:app --host 0.0.0.0 --port $PORT
```

#### 2. Créer `runtime.txt`

```
python-3.10.13
```

#### 3. Déployer

```bash
# Installer Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Créer l'app
heroku create semiconductor-ml-api

# Déployer
git push heroku main

# Ouvrir
heroku open
```

**Note** : Heroku n'a plus de free tier depuis novembre 2022

---

### Option 5 : Google Cloud Run

**Avantages** : Serverless, auto-scaling, pay-per-use

#### 1. Installer gcloud CLI

```bash
# https://cloud.google.com/sdk/docs/install
```

#### 2. Build et push l'image

```bash
# Authentification
gcloud auth login
gcloud config set project YOUR_PROJECT_ID

# Build avec Cloud Build
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/semiconductor-ml

# Ou avec Docker local
docker build -t gcr.io/YOUR_PROJECT_ID/semiconductor-ml .
docker push gcr.io/YOUR_PROJECT_ID/semiconductor-ml
```

#### 3. Déployer sur Cloud Run

```bash
gcloud run deploy semiconductor-ml \
  --image gcr.io/YOUR_PROJECT_ID/semiconductor-ml \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --memory 1Gi \
  --cpu 1
```

**URL** : `https://semiconductor-ml-xxxxx-ew.a.run.app`

---

## 🔒 Sécurité en Production

### 1. Variables d'Environnement

Ne jamais commit les secrets ! Utiliser `.env` (non versionné)

```bash
cp .env.example .env
# Éditer .env avec vos vraies valeurs
```

### 2. HTTPS/SSL

**Obligatoire** en production :
- Render/Heroku/Cloud Run : Automatique
- VPS : Nginx + Let's Encrypt (gratuit)

### 3. Rate Limiting

Ajouter dans `src/api.py` :

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/predict")
@limiter.limit("100/minute")
async def predict(...):
    ...
```

### 4. CORS

Pour API publique :

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://votre-frontend.com"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)
```

---

## 📊 Monitoring

### Health Check Automatique

Tous les services cloud appellent `/health` régulièrement

### Logs

#### Docker

```bash
docker logs -f semiconductor-api
```

#### Systemd

```bash
sudo journalctl -u semiconductor-api -f
```

### Sentry (Monitoring d'erreurs)

```bash
pip install sentry-sdk
```

Dans `src/api.py` :

```python
import sentry_sdk

sentry_sdk.init(
    dsn="https://xxx@sentry.io/xxx",
    environment="production",
)
```

---

## 🧪 Tests Post-Déploiement

### 1. Health Check

```bash
curl https://votre-url.com/health
```

Attendu :

```json
{
  "status": "healthy",
  "model": "Random Forest Optimisé",
  ...
}
```

### 2. Prédiction Test

```bash
curl -X POST https://votre-url.com/predict \
  -H "Content-Type: application/json" \
  -d '{
    "samples": [{
      "sensor_1": 0.5,
      ...
    }]
  }'
```

### 3. Load Test (optionnel)

```bash
pip install locust

# Créer locustfile.py
locust -f locustfile.py --host=https://votre-url.com
```

---

## 🔄 CI/CD avec GitHub Actions

Créer `.github/workflows/deploy.yml` :

```yaml
name: Deploy to Render

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy to Render
        env:
          RENDER_API_KEY: ${{ secrets.RENDER_API_KEY }}
        run: |
          curl -X POST https://api.render.com/deploy/srv-xxx?key=$RENDER_API_KEY
```

---

## 🆘 Troubleshooting Production

### Container ne démarre pas

```bash
docker logs semiconductor-api
# Vérifier les erreurs de dépendances ou chemins
```

### Port déjà utilisé

```bash
# Trouver le processus
sudo lsof -i :8000

# Tuer le processus
sudo kill -9 <PID>
```

### Modèle introuvable

Vérifier que `deployment_package.pkl` est bien dans l'image Docker :

```bash
docker run --rm semiconductor-ml ls -la deployment_package.pkl
```

### Mémoire insuffisante

Augmenter les ressources :
- Docker : `docker run -m 2g ...`
- Cloud Run : `--memory 2Gi`
- Heroku : Upgrade dyno

---

## 📞 Support

En cas de problème :
1. Vérifier les logs
2. Tester localement avec les mêmes variables d'env
3. Consulter la documentation du provider
4. Ouvrir une issue GitHub

---

**🎉 Félicitations ! Votre API est maintenant en production !**
