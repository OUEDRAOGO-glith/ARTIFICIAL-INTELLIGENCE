# =============================================================================
# SOLUTION AVEC FASTAPI (Recommandé pour la production)
# =============================================================================

print("\n" + "="*70)
print("DÉPLOIEMENT AVEC FASTAPI")
print("="*70)

# Installation nécessaire : pip install fastapi uvicorn
try:
    from fastapi import FastAPI, HTTPException, File, UploadFile
    from fastapi.responses import JSONResponse, HTMLResponse
    import uvicorn
    import joblib
    import pandas as pd
    import numpy as np
    from typing import List, Dict, Optional
    import io
    import os
    
    # Créer l'application FastAPI
    app = FastAPI(
        title="API Contrôle Qualité Semi-conducteurs",
        description="API pour prédire la qualité des semi-conducteurs",
        version="1.0.0"
    )
    
    # Charger le modèle
    print("🔧 Chargement du modèle...")
    if os.path.exists("deployment_package.pkl"):
        deployment_package = joblib.load("deployment_package.pkl")
    else:
        # Fallback si le package n'est pas à la racine
        deployment_package = joblib.load("../deployment_package.pkl")
        
    model = deployment_package['model']
    imputer = deployment_package['imputer']
    scaler = deployment_package['scaler']
    selected_features = deployment_package['selected_features']
    threshold = deployment_package['threshold']
    
    print(f"✅ Modèle chargé: {len(selected_features)} features")
    
    class QualityPredictor:
        def preprocess(self, input_data: pd.DataFrame) -> pd.DataFrame:
            data = input_data.copy()
            
            if 'Phase' in data.columns:
                data['Phase'] = data['Phase'].fillna('Unknown')
                phase_dummies = pd.get_dummies(data['Phase'], prefix='Phase')
                
                expected_phase_cols = [col for col in selected_features if 'Phase_' in col]
                for col in expected_phase_cols:
                    if col not in phase_dummies.columns:
                        phase_dummies[col] = 0
                
                phase_dummies = phase_dummies[expected_phase_cols]
                data = data.drop('Phase', axis=1)
                data = pd.concat([data, phase_dummies], axis=1)
            
            missing_cols = set(selected_features) - set(data.columns)
            for col in missing_cols:
                if 'Phase_' not in col:
                    data[col] = 0
            
            data = data[selected_features]
            data_imputed = imputer.transform(data)
            data_imputed = pd.DataFrame(data_imputed, columns=selected_features)
            data_scaled = scaler.transform(data_imputed)
            
            return pd.DataFrame(data_scaled, columns=selected_features)
        
        def predict(self, input_data: pd.DataFrame, custom_threshold: float = None):
            if custom_threshold is None:
                custom_threshold = threshold
                
            processed_data = self.preprocess(input_data)
            probabilities = model.predict_proba(processed_data)[:, 1]
            predictions = (probabilities >= custom_threshold).astype(int)
            
            results = []
            for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
                results.append({
                    'product_id': i,
                    'defect_probability': float(prob),
                    'prediction': int(pred),
                    'quality': 'DEFECT' if pred == 1 else 'GOOD',
                    'confidence': float(prob) if pred == 1 else float(1 - prob),
                    'threshold_used': float(custom_threshold)
                })
            
            return results, probabilities
    
    predictor = QualityPredictor()
    
    @app.get("/", response_class=HTMLResponse)
    async def home():
        return """
        <html>
            <head>
                <title>API Contrôle Qualité</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 40px; }
                    h1 { color: #333; }
                    .endpoint { background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }
                    code { background: #e0e0e0; padding: 2px 5px; border-radius: 3px; }
                </style>
            </head>
            <body>
                <h1>🔬 API Contrôle Qualité des Semi-conducteurs</h1>
                <p>Modèle Random Forest pour détection de défauts</p>
                
                <h2>📡 Endpoints:</h2>
                
                <div class="endpoint">
                    <strong>GET</strong> <a href="/health">/health</a><br>
                    Vérifier l'état de l'API
                </div>
                
                <div class="endpoint">
                    <strong>POST</strong> <a href="/docs">/predict</a> (voir documentation)<br>
                    Faire des prédictions
                </div>
                
                <div class="endpoint">
                    <strong>GET</strong> <a href="/docs">/docs</a><br>
                    Documentation interactive Swagger/OpenAPI
                </div>
                
                <h2>📊 Modèle:</h2>
                <ul>
                    <li>Algorithm: Random Forest</li>
                    <li>Features: """ + str(len(selected_features)) + """</li>
                    <li>Seuil: """ + str(threshold) + """</li>
                </ul>
            </body>
        </html>
        """
    
    @app.get("/health")
    async def health_check():
        return {
            "status": "healthy",
            "model": "Random Forest Optimisé",
            "features": len(selected_features),
            "threshold": float(threshold),
            "version": "1.0.0"
        }
    
    @app.post("/predict")
    async def predict(data: Dict):
        try:
            if 'samples' not in data:
                raise HTTPException(status_code=400, detail="No samples provided")
            
            input_df = pd.DataFrame(data['samples'])
            custom_threshold = data.get('threshold', threshold)
            
            predictions, probabilities = predictor.predict(input_df, custom_threshold)
            
            # Statistiques
            predictions_array = [p['prediction'] for p in predictions]
            stats = {
                'total_samples': len(predictions),
                'defect_count': sum(predictions_array),
                'good_count': len(predictions) - sum(predictions_array),
                'defect_rate': sum(predictions_array) / len(predictions) * 100,
                'mean_probability': float(np.mean(probabilities))
            }
            
            return {
                'success': True,
                'predictions': predictions,
                'statistics': stats,
                'threshold_used': float(custom_threshold)
            }
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
    
    # Lancer le serveur dans un thread pour éviter de bloquer si importé
    if __name__ == "__main__":
        print("\n🚀 Démarrage de FastAPI sur http://localhost:8000")
        uvicorn.run(app, host="0.0.0.0", port=8000)
    
except ImportError:
    print("\n⚠️ FastAPI n'est pas installé. Installation : pip install fastapi uvicorn")
