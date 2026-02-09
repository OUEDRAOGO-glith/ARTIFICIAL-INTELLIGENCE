@echo off
echo 🔬 Démarrage du Dashboard de Contrôle Qualité
echo.

REM Naviguer vers le dossier du projet
cd /d "C:\Users\HP USER\Desktop\2A\S8\IA2.0\Semiconducteur_ML_Project"

REM Vérifier si Streamlit est installé
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo 📦 Installation de Streamlit et dépendances...
    pip install streamlit pandas numpy scikit-learn plotly joblib
)

echo.
echo 🚀 Lancement du dashboard...
echo 🌐 Accès: http://localhost:8501
echo 📋 Appuyez sur Ctrl+C pour arrêter
echo.

streamlit run dashboard_final.py

pause
