import joblib
from pathlib import Path
import traceback

paths = [
    Path("Semiconducteur_ML_Project/models/best_random_forest_model.pkl"),
    Path("Semiconducteur_ML_Project/deployment_package.pkl"),
    Path("Semiconducteur_ML_Project/deployment/deployment_package.pkl"),
    Path("Semiconducteur_ML_Project/notebooks/deployment_package.pkl"),
]

for p in paths:
    print('\n--- Testing', p)
    print('Exists:', p.exists())
    if not p.exists():
        continue
    try:
        obj = joblib.load(p)
        print('Loaded type:', type(obj))
        if isinstance(obj, dict):
            print('Keys:', list(obj.keys()))
        else:
            print('Object repr (truncated):', repr(obj)[:200])
    except Exception as e:
        print('ERROR:', e)
        traceback.print_exc()
