@echo off
echo ================================
echo   DEPLOIEMENT EN 5 ETAPES
echo ================================
echo.

REM Naviguer vers le dossier du projet
cd /d "%~dp0"

echo [1/5] Verification des fichiers...
if not exist "deployment_package.pkl" (
    echo ERREUR: deployment_package.pkl introuvable!
    echo Verifiez que le modele est bien entraine.
    pause
    exit /b 1
)

if not exist "requirements.txt" (
    echo ERREUR: requirements.txt introuvable!
    pause
    exit /b 1
)

echo     OK - Fichiers presents
echo.

echo [2/5] Test de l'API en local...
echo Demarrage de l'API pour test (15 secondes)...
start /B python -m uvicorn src.api:app --host 127.0.0.1 --port 8000
timeout /t 5 /nobreak >nul

REM Test simple du health endpoint
curl -s http://localhost:8000/health >nul 2>&1
if errorlevel 1 (
    echo ATTENTION: API ne repond pas, mais continuons...
) else (
    echo     OK - API fonctionne localement
)

REM Arreter l'API test
taskkill /F /IM python.exe /FI "WINDOWTITLE eq uvicorn*" >nul 2>&1
echo.

echo [3/5] Preparation Git...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Git n'est pas installe!
    echo Telechargez Git depuis: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo     OK - Git installe
echo.

REM Verifier si deja initialise
if not exist ".git" (
    echo Initialisation du repository Git...
    git init
    git add .
    git commit -m "Initial commit - Ready for deployment"
    echo     Repository Git cree!
) else (
    echo     Repository Git deja initialise
)
echo.

echo [4/5] Instructions pour GitHub...
echo.
echo ACTIONS MANUELLES REQUISES:
echo.
echo 1. Allez sur https://github.com/new
echo 2. Creez un repository nomme "semiconductor-ml"
echo 3. NE PAS cocher "Initialize with README"
echo 4. Cliquez "Create repository"
echo.
echo 5. Copiez ces commandes dans un nouveau terminal:
echo.
echo    git remote add origin https://github.com/VOTRE-USERNAME/semiconductor-ml.git
echo    git branch -M main
echo    git push -u origin main
echo.
pause
echo.

echo [5/5] Instructions pour Render.com...
echo.
echo DERNIERE ETAPE:
echo.
echo 1. Allez sur https://render.com
echo 2. Cliquez "Sign up" avec GitHub
echo 3. Cliquez "New +" puis "Web Service"
echo 4. Selectionnez votre repo "semiconductor-ml"
echo 5. Render detecte automatiquement render.yaml
echo 6. Cliquez "Create Web Service"
echo.
echo Attendez 3-5 minutes...
echo Votre API sera accessible a une URL du type:
echo https://semiconductor-ml-api-xxx.onrender.com
echo.
echo TESTEZ avec:
echo https://semiconductor-ml-api-xxx.onrender.com/health
echo.

echo ================================
echo   DEPLOIEMENT PREPARE!
echo ================================
echo.
echo Suivez les etapes affichees ci-dessus.
echo.
echo Pour plus d'aide: voir GUIDE_DEPLOIEMENT_SIMPLE.md
echo.
pause
