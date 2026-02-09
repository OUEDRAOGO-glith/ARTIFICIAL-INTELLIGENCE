import requests
import pandas as pd
import numpy as np
import json
from pathlib import Path

def test_api_prediction():
    # 1. Charger une ligne de données pour le test
    data_path = Path("data/raw/uci-secom.csv")
    if not data_path.exists():
        data_path = Path("data/raw/SECOM.csv")
    
    if not data_path.exists():
        print("❌ Fichier de données introuvable pour le test.")
        return

    print("📖 Chargement des données de test...")
    # On charge juste la première ligne (en ignorant la colonne Pass/Fail et Time si elles existent)
    df = pd.read_csv(data_path, sep=None, engine='python', nrows=5)
    
    # Prétraitement rapide : on garde uniquement les colonnes numériques (capteurs)
    # Note: L'API s'attend à recevoir une liste de features numériques
    test_features = df.select_dtypes(include=[np.number]).drop(columns=['Pass/Fail'], errors='ignore').iloc[0].tolist()

    # 2. Préparer la requête pour l'API
    url = "http://127.0.0.1:8000/predict"
    payload = {
        "features": test_features
    }

    print(f"🚀 Envoi de la requête à {url}...")
    
    try:
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ RÉPONSE DE L'API :")
            print(f"   - État de la ligne : {result['prediction']}")
            print(f"   - Probabilité de défaut : {result['probability']}")
        else:
            print(f"\n❌ ERREUR API ({response.status_code}) : {response.text}")
            print("💡 Assurez-vous que l'API est lancée avec 'uvicorn src.api:app --reload'")
            
    except requests.exceptions.ConnectionError:
        print("\n❌ CONNEXION IMPOSSIBLE : L'API n'est pas lancée.")
        print("💡 Commande à exécuter dans un autre terminal : uvicorn src.api:app --reload")

if __name__ == "__main__":
    test_api_prediction()
