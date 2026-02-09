# ✅ Checklist de Déploiement

## Avant de Déployer

### 1. Fichiers Requis
- [ ] `deployment_package.pkl` existe (modèle + preprocessing)
- [ ] `requirements.txt` complet avec toutes les dépendances
- [ ] `src/api.py` contient le code FastAPI
- [ ] `dashboard_final.py` pour le dashboard Streamlit
- [ ] `render.yaml` configuré pour Render.com
- [ ] `Dockerfile` pour déploiement Docker
- [ ] `.env.example` comme template de configuration

### 2. Tests Locaux
- [ ] API fonctionne localement : `uvicorn src.api:app --reload`
- [ ] Dashboard fonctionne : `streamlit run dashboard_final.py`
- [ ] Endpoint `/health` retourne 200
- [ ] Endpoint `/predict` accepte et traite les données
- [ ] Test avec `test_deployment.py` passe : `python test_deployment.py`

### 3. Code Qualité
- [ ] Pas d'erreurs Python (syntax check)
- [ ] Imports fonctionnent correctement
- [ ] Chemins de fichiers sont relatifs (pas absolus)
- [ ] Pas de credentials en dur dans le code
- [ ] Logs configurés proprement

### 4. Git & GitHub
- [ ] Repository Git initialisé : `git init`
- [ ] Fichiers ajoutés : `git add .`
- [ ] Premier commit : `git commit -m "Initial commit"`
- [ ] Repository GitHub créé
- [ ] Remote ajouté : `git remote add origin <URL>`
- [ ] Code pushé : `git push -u origin main`
- [ ] `.gitignore` configuré (pour exclure venv, __pycache__, etc.)

---

## Déploiement sur Render.com

### Étape 1 : Compte
- [ ] Compte Render.com créé (avec GitHub)
- [ ] Repository GitHub connecté

### Étape 2 : Configuration
- [ ] "New Web Service" créé
- [ ] Repository sélectionné
- [ ] `render.yaml` détecté automatiquement
- [ ] Variables d'environnement définies (si nécessaire)

### Étape 3 : Build
- [ ] Build démarre automatiquement
- [ ] Logs de build vérifiés (pas d'erreurs)
- [ ] Dependencies installées correctement
- [ ] Status passe à "Live" (vert)

### Étape 4 : Tests Post-Déploiement
- [ ] URL du service accessible
- [ ] `/health` retourne status healthy
- [ ] `/docs` affiche Swagger UI
- [ ] Test de prédiction fonctionne
- [ ] Temps de réponse acceptable (<1s)

---

## Déploiement Docker (Optionnel)

### Build
- [ ] Docker Desktop installé et démarré
- [ ] Image construite : `docker build -t semiconductor-ml .`
- [ ] Pas d'erreurs de build
- [ ] Taille d'image raisonnable (<1GB)

### Run
- [ ] Container démarre : `docker run -p 8000:8000 semiconductor-ml`
- [ ] Logs propres (pas de crashs)
- [ ] API accessible sur localhost:8000
- [ ] Tests passent

### Push (si hébergement Docker)
- [ ] Tag avec version : `docker tag semiconductor-ml:latest user/semiconductor-ml:v1.0`
- [ ] Push vers Docker Hub ou registre privé
- [ ] Pull et test sur machine distante

---

## Déploiement VPS (Optionnel)

### Serveur
- [ ] VPS provisionné (Ubuntu 22.04)
- [ ] SSH configuré et accès fonctionnel
- [ ] Firewall configuré (ports 22, 80, 443, 8000)
- [ ] Nom de domaine pointé (si applicable)

### Installation
- [ ] Python 3.10+ installé
- [ ] Git installé
- [ ] Repository cloné sur serveur
- [ ] Virtual env créé
- [ ] Dependencies installées

### Service
- [ ] Systemd service créé
- [ ] Service activé au démarrage
- [ ] Service démarré et running
- [ ] Logs accessibles : `journalctl -u semiconductor-api`

### Nginx (si HTTPS)
- [ ] Nginx installé
- [ ] Configuration créée
- [ ] Certbot SSL configuré
- [ ] HTTPS fonctionnel

---

## Vérifications Post-Déploiement

### Fonctionnel
- [ ] API accessible publiquement
- [ ] Toutes les routes fonctionnent
- [ ] Prédictions correctes
- [ ] Gestion d'erreurs fonctionne
- [ ] Logs enregistrés correctement

### Performance
- [ ] Temps de réponse <200ms (hors cold start)
- [ ] Mémoire utilisée stable
- [ ] CPU usage normal (<50% en idle)
- [ ] Pas de memory leaks

### Monitoring
- [ ] Health checks configurés
- [ ] Logs accessibles
- [ ] Alertes configurées (optionnel)
- [ ] Uptime monitoring (UptimeRobot, etc.)

### Sécurité
- [ ] HTTPS activé (SSL)
- [ ] Pas de secrets exposés
- [ ] CORS configuré si nécessaire
- [ ] Rate limiting activé (optionnel)
- [ ] Authentication si données sensibles

---

## Documentation

- [ ] README.md mis à jour avec URL de production
- [ ] Instructions d'utilisation de l'API
- [ ] Exemples de requêtes curl/Python
- [ ] Contact/support défini
- [ ] License spécifiée

---

## Maintenance

### Régulier
- [ ] Vérifier logs (1x/semaine)
- [ ] Monitor uptime
- [ ] Vérifier espace disque
- [ ] Mettre à jour dependencies (sécurité)

### En cas de problème
- [ ] Logs Render Dashboard
- [ ] Restart service si nécessaire
- [ ] Rollback si bug déployé
- [ ] Contacter support si infrastructure

---

## 🎯 Quick Start (Déploiement en 10 min)

Si vous voulez déployer **MAINTENANT** sans lire tout ça :

```powershell
# 1. Tester localement
python test_deployment.py

# 2. Git
git init
git add .
git commit -m "Ready for deployment"

# 3. GitHub
# Créer repo sur github.com puis:
git remote add origin https://github.com/VOTRE-USERNAME/semiconductor-ml.git
git push -u origin main

# 4. Render.com
# Aller sur render.com → New Web Service → Sélectionner repo → Deploy
```

**C'EST TOUT !**

---

## 📞 En Cas de Problème

| Problème | Solution |
|----------|----------|
| Build fail sur Render | Vérifier logs, souvent dépendances manquantes |
| API ne démarre pas | Vérifier que `deployment_package.pkl` est dans le repo |
| Health check fail | Vérifier le port (Render utilise `$PORT` automatiquement) |
| Prédictions incorrectes | Vérifier ordre des features et preprocessing |
| Cold start lent | Normal sur free tier, upgrade ou keep-alive |

**Ressources** :
- [Render Docs](https://render.com/docs)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- GUIDE_DEPLOIEMENT_SIMPLE.md (dans ce projet)

---

**Dernière vérification avant déploiement** :

```powershell
python test_deployment.py
```

Si tout est ✅ → GO DEPLOY ! 🚀
