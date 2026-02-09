# 📝 Commandes Git - Guide Rapide

## 🎯 Pour Pousser vers GitHub MAINTENANT

### Option 1 : Script Automatique (Recommandé)

**Double-cliquez sur** : `PUSH_TO_GITHUB.bat`

Le script va tout faire automatiquement ! ✨

---

### Option 2 : Commandes Manuelles

Si vous préférez comprendre ce que vous faites :

```powershell
# Naviguer vers le projet
cd "c:\Users\HP USER\Desktop\2A\S8\IA2.0\Semiconducteur_ML_Project"

# 1. Mettre à jour le remote GitHub
git remote set-url origin https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git

# 2. Vérifier le remote
git remote -v

# 3. Ajouter tous les fichiers
git add .

# 4. Voir ce qui va être commité
git status

# 5. Commit
git commit -m "Deployment ready - Full ML project with API and Dashboard"

# 6. Push vers GitHub
git push -u origin main
```

**Note** : Si c'est votre premier push et que le repo distant a déjà du contenu, vous devrez peut-être faire :

```powershell
git push -u origin main --force
```

⚠️ **ATTENTION** : `--force` écrase le contenu distant. Utilisez seulement si vous êtes sûr !

---

## 🔐 Authentification GitHub

### Méthode 1 : GitHub CLI (Recommandée)

```powershell
# Installer GitHub CLI depuis https://cli.github.com/

# Se connecter
gh auth login

# Puis pousser normalement
git push -u origin main
```

### Méthode 2 : Personal Access Token

Si Git vous demande un mot de passe :

1. **Générer un token** :
   - Aller sur [github.com/settings/tokens](https://github.com/settings/tokens)
   - "Generate new token (classic)"
   - Cocher "repo" scope
   - Générer et copier le token

2. **Utiliser le token** comme mot de passe lors du push

### Méthode 3 : SSH Keys

Pour ne plus avoir à entrer de mot de passe :

```powershell
# Générer une clé SSH
ssh-keygen -t ed25519 -C "votre-email@example.com"

# Copier la clé publique
cat ~/.ssh/id_ed25519.pub

# Ajouter sur GitHub : Settings → SSH and GPG keys → New SSH key

# Changer l'URL du remote en SSH
git remote set-url origin git@github.com:OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git
```

---

## 📋 Commandes Git Utiles

### Vérifier l'état

```powershell
# Voir les changements
git status

# Voir l'historique
git log --oneline

# Voir les remotes
git remote -v
```

### Annuler des changements

```powershell
# Annuler un fichier avant commit
git restore nom_fichier.py

# Annuler tous les changements non commités
git restore .

# Annuler le dernier commit (garde les changements)
git reset --soft HEAD~1

# Annuler le dernier commit (PERD les changements)
git reset --hard HEAD~1
```

### Branches

```powershell
# Créer une nouvelle branche
git checkout -b ma-branche

# Changer de branche
git checkout main

# Voir toutes les branches
git branch -a

# Merger une branche
git merge ma-branche
```

### Synchroniser avec GitHub

```powershell
# Récupérer les changements
git pull origin main

# Pousser les changements
git push origin main

# Forcer le push (ATTENTION!)
git push origin main --force
```

---

## 🐛 Résolution de Problèmes

### Problème : "failed to push some refs"

**Cause** : Le repo distant a des commits que vous n'avez pas localement

**Solution 1** : Pull puis push
```powershell
git pull origin main --rebase
git push origin main
```

**Solution 2** : Force push (écrase le distant)
```powershell
git push origin main --force
```

---

### Problème : "fatal: refusing to merge unrelated histories"

**Cause** : Le repo local et distant n'ont pas d'historique commun

**Solution** :
```powershell
git pull origin main --allow-unrelated-histories
git push origin main
```

---

### Problème : Authentication failed

**Solutions** :
1. Utiliser GitHub CLI : `gh auth login`
2. Générer un Personal Access Token
3. Configurer SSH keys

---

### Problème : Fichiers trop gros

**Erreur** : "file exceeds GitHub's file size limit"

**Solution** :
```powershell
# Identifier les gros fichiers
git ls-files -z | xargs -0 du -h | sort -h -r | head -20

# Ajouter au .gitignore
echo "data/raw/*.csv" >> .gitignore

# Retirer du staging
git rm --cached data/raw/big_file.csv

# Commit et push
git commit -m "Remove large files"
git push origin main
```

---

## 🎯 Workflow Recommandé

### Première fois (Setup)

```powershell
# 1. Cloner ou initialiser
git init

# 2. Configurer l'identité
git config --global user.name "Votre Nom"
git config --global user.email "votre-email@example.com"

# 3. Ajouter le remote
git remote add origin https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git

# 4. Premier push
git add .
git commit -m "Initial commit"
git push -u origin main
```

### Workflow quotidien

```powershell
# 1. Pull pour synchroniser
git pull origin main

# 2. Faire vos modifications...

# 3. Ajouter les changements
git add .

# 4. Commit
git commit -m "Description des changements"

# 5. Push
git push origin main
```

---

## 📚 Ressources

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)

---

## ✅ Quick Start

**Pour pousser MAINTENANT** :

```powershell
# Option Rapide
.\PUSH_TO_GITHUB.bat

# Ou manuellement
git remote set-url origin https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git
git add .
git commit -m "ML project deployment ready"
git push -u origin main
```

**Ensuite** : Vérifiez sur [github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE](https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE) que tout est là !

---

**Besoin d'aide ?** Exécutez `PUSH_TO_GITHUB.bat` qui vous guidera étape par étape ! 🚀
