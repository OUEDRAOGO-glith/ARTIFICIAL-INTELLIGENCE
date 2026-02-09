"""
Script de test pour vérifier que tout est prêt pour le déploiement
Exécuter avant de déployer pour éviter les erreurs
"""

import os
import sys
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_file(filepath, description):
    """Vérifier qu'un fichier existe"""
    if Path(filepath).exists():
        print(f"✅ {description}: OK")
        return True
    else:
        print(f"❌ {description}: MANQUANT - {filepath}")
        return False

def check_package(package_name):
    """Vérifier qu'un package Python est installé"""
    try:
        __import__(package_name)
        print(f"✅ Package '{package_name}': OK")
        return True
    except ImportError:
        print(f"❌ Package '{package_name}': MANQUANT")
        return False

def test_model_loading():
    """Tester le chargement du modèle"""
    try:
        import joblib
        pkg = joblib.load('deployment_package.pkl')
        
        required_keys = ['model', 'imputer', 'scaler', 'selected_features', 'threshold']
        missing_keys = [key for key in required_keys if key not in pkg]
        
        if missing_keys:
            print(f"❌ Deployment package incomplet. Clés manquantes: {missing_keys}")
            return False
        
        print(f"✅ Modèle chargé: {len(pkg['selected_features'])} features, threshold={pkg['threshold']:.3f}")
        return True
    except Exception as e:
        print(f"❌ Erreur chargement modèle: {e}")
        return False

def test_api_import():
    """Tester que l'API peut être importée"""
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from src import api
        print("✅ API importable: OK")
        return True
    except Exception as e:
        print(f"❌ Erreur import API: {e}")
        return False

def check_requirements():
    """Vérifier requirements.txt"""
    if not Path('requirements.txt').exists():
        print("❌ requirements.txt manquant")
        return False
    
    with open('requirements.txt', 'r') as f:
        content = f.read()
    
    required = ['pandas', 'numpy', 'scikit-learn', 'fastapi', 'uvicorn', 'streamlit', 'joblib', 'plotly']
    missing = [pkg for pkg in required if pkg not in content]
    
    if missing:
        print(f"❌ Packages manquants dans requirements.txt: {missing}")
        return False
    
    print("✅ requirements.txt complet")
    return True

def check_deployment_files():
    """Vérifier les fichiers de déploiement"""
    files = {
        'render.yaml': 'Configuration Render',
        'Dockerfile': 'Configuration Docker',
        '.dockerignore': 'Docker ignore',
        '.env.example': 'Template variables d\'env'
    }
    
    all_ok = True
    for filepath, desc in files.items():
        if not check_file(filepath, desc):
            all_ok = False
    
    return all_ok

def main():
    print_header("TEST DE DÉPLOIEMENT")
    print("Vérification que tout est prêt pour le déploiement...\n")
    
    results = []
    
    # 1. Fichiers essentiels
    print_header("1. FICHIERS ESSENTIELS")
    results.append(check_file('deployment_package.pkl', 'Modèle empaqueté'))
    results.append(check_file('requirements.txt', 'Requirements'))
    results.append(check_file('src/api.py', 'Code API'))
    results.append(check_file('dashboard_final.py', 'Dashboard'))
    
    # 2. Packages Python
    print_header("2. DÉPENDANCES PYTHON")
    essential_packages = ['pandas', 'numpy', 'sklearn', 'fastapi', 'uvicorn', 'streamlit', 'joblib', 'plotly']
    for pkg in essential_packages:
        results.append(check_package(pkg))
    
    # 3. Modèle
    print_header("3. MODÈLE ML")
    results.append(test_model_loading())
    
    # 4. API
    print_header("4. API FASTAPI")
    results.append(test_api_import())
    
    # 5. Requirements.txt
    print_header("5. REQUIREMENTS.TXT")
    results.append(check_requirements())
    
    # 6. Fichiers de déploiement
    print_header("6. FICHIERS DE DÉPLOIEMENT")
    results.append(check_deployment_files())
    
    # Résultat final
    print_header("RÉSULTAT")
    
    if all(results):
        print("\n🎉 TOUT EST PRÊT POUR LE DÉPLOIEMENT ! 🎉\n")
        print("Prochaines étapes:")
        print("1. Exécuter: git init (si pas déjà fait)")
        print("2. Exécuter: git add .")
        print("3. Exécuter: git commit -m 'Ready for deployment'")
        print("4. Créer un repo sur GitHub")
        print("5. Exécuter: git remote add origin <URL>")
        print("6. Exécuter: git push -u origin main")
        print("7. Aller sur render.com et déployer")
        print("\nOu exécutez: DEPLOY_MAINTENANT.bat")
        return 0
    else:
        print("\n⚠️ CERTAINS PROBLÈMES DOIVENT ÊTRE RÉSOLUS\n")
        print("Corrigez les erreurs ci-dessus avant de déployer.")
        return 1

if __name__ == "__main__":
    exit(main())
