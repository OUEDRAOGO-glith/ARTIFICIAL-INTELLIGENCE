import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from fpdf import FPDF

# --- CONFIGURATION ---
st.set_page_config(page_title="Semiconductor Intelligence - FIXED 🏭", layout="wide")

# --- CHARGEMENT DU PACKAGE DE DÉPLOIEMENT ---
@st.cache_resource
def load_deployment_package():
    pkg_path = Path("deployment_package.pkl")
    if pkg_path.exists():
        return joblib.load(pkg_path)
    return None

pkg = load_deployment_package()

if pkg:
    model = pkg['model']
    scaler = pkg['scaler']
    imputer = pkg['imputer']
    selected_features = pkg['selected_features']
    threshold = pkg.get('threshold', 0.257)
    st.sidebar.success("✅ Package de déploiement chargé !")
else:
    st.sidebar.error("❌ deployment_package.pkl introuvable !")
    st.stop()

# --- SIDEBAR & EXPORT ---
with st.sidebar:
    st.title("Admin Panel")
    if st.button("📄 Rapport de Validation"):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, "Rapport de Performance Qualite", ln=True, align='C')
        pdf.ln(10)
        pdf.set_font("Arial", '', 12)
        pdf.cell(0, 10, f"- Modele: {type(model).__name__}", ln=True)
        pdf.cell(0, 10, f"- Features selectionnees: {len(selected_features)}", ln=True)
        pdf.cell(0, 10, f"- Seuil recommande: {threshold}", ln=True)
        st.download_button("⬇️ Télécharger PDF", pdf.output(dest='S').encode('latin-1'), "Rapport_Stabilité.pdf")

    st.divider()
    custom_threshold = st.slider("Seuil de détection", 0.0, 1.0, float(threshold), 0.05)

# --- UI PRINCIPALE ---
st.title("🏭 Semiconductor Quality Control - Fixed Dashboard")
st.markdown("### Système opérationnel utilisant le package de déploiement consolidé")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Prédiction sur données réelles")
    uploaded_file = st.file_uploader("Charger un lot de test (CSV)", type="csv")
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        if st.button("Lancer l'analyse"):
            # Prétraitement rigoureux
            X = df.copy()
            if 'Time' in X.columns: X = X.drop('Time', axis=1)
            
            # Gestion de la Phase si présente
            if 'Phase' in X.columns:
                X['Phase'] = X['Phase'].fillna('Unknown')
                phase_dummies = pd.get_dummies(X['Phase'], prefix='Phase')
                expected_phase_cols = [col for col in selected_features if 'Phase_' in col]
                for col in expected_phase_cols:
                    if col not in phase_dummies.columns: phase_dummies[col] = 0
                X = pd.concat([X.drop('Phase', axis=1), phase_dummies[expected_phase_cols]], axis=1)
            
            # Alignement des colonnes
            for col in selected_features:
                if col not in X.columns: X[col] = 0
            X = X[selected_features]
            
            # Imputation et Scaling
            X_imputed = imputer.transform(X)
            X_scaled = scaler.transform(X_imputed)
            
            # Prédire
            probs = model.predict_proba(X_scaled)[:, 1]
            preds = (probs >= custom_threshold).astype(int)
            
            # Afficher
            df['Qualité'] = ["❌ DÉFAUT" if p == 1 else "✅ BON" for p in preds]
            df['Probabilité Défaut'] = [f"{p*100:.1f}%" for p in probs]
            
            st.warning(f"⚠️ {preds.sum()} produits défectueux détectés !")
            st.dataframe(df[['Qualité', 'Probabilité Défaut']].head(20), use_container_width=True)

with col2:
    st.subheader("📈 Statistiques de Stabilité")
    st.metric("Features actives", len(selected_features))
    st.metric("Seuil par défaut", threshold)
    st.info("Ce dashboard utilise un package unique pour garantir l'absence de dérive entre les modèles et le prétraitement.")
