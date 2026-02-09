@echo off
echo ========================================
echo   PUSH VERS GITHUB
echo ========================================
echo.

REM Naviguer vers le dossier du projet
cd /d "%~dp0"

echo [1/6] Verification de Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Git n'est pas installe!
    echo Telechargez depuis: https://git-scm.com/download/win
    pause
    exit /b 1
)
echo     OK - Git installe
echo.

echo [2/6] Mise a jour du remote GitHub...
echo Repository cible: https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git
echo.

REM Vérifier si le remote existe déjà
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo Ajout du remote 'origin'...
    git remote add origin https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git
) else (
    echo Mise a jour du remote 'origin'...
    git remote set-url origin https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE.git
)

echo     OK - Remote configure
echo.

echo [3/6] Ajout de tous les fichiers...
git add .
echo     OK - Fichiers ajoutes
echo.

echo [4/6] Verification du statut...
git status
echo.

echo [5/6] Commit des changements...
set /p commit_msg="Entrez un message de commit (ou appuyez sur Entree pour le message par defaut): "
if "%commit_msg%"=="" (
    set commit_msg=Deployment ready - Full ML project with API and Dashboard
)

git commit -m "%commit_msg%"
if errorlevel 1 (
    echo ATTENTION: Rien a commiter ou erreur de commit
    echo Verification...
    git status
)
echo.

echo [6/6] Push vers GitHub...
echo.
echo IMPORTANT: Vous allez peut-etre devoir entrer vos identifiants GitHub
echo.
pause

git push -u origin main

if errorlevel 1 (
    echo.
    echo ERREUR: Le push a echoue!
    echo.
    echo Solutions possibles:
    echo 1. Verifiez vos identifiants GitHub
    echo 2. Verifiez que le repository existe sur GitHub
    echo 3. Si premiere fois: git push -u origin main --force
    echo.
    echo Pour forcer le push (ATTENTION - ecrase le remote):
    echo git push -u origin main --force
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   SUCCESS! 
echo ========================================
echo.
echo Votre projet est maintenant sur GitHub!
echo URL: https://github.com/OUEDRAOGO-glith/ARTIFICIAL-INTELLIGENCE
echo.
echo Prochaines etapes:
echo 1. Verifiez sur github.com que tous les fichiers sont la
echo 2. Deployez sur Render.com (voir GUIDE_DEPLOIEMENT_SIMPLE.md)
echo.
pause
