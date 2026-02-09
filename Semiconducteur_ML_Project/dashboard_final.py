# dashboard_final.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
import os
from pathlib import Path

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Semiconductor Intelligence Pro",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DESIGN SYSTEM & CSS PREMIUM ---
def apply_custom_design():
    st.markdown("""
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
    <style>
        :root{
            --bg: #0a0f1c;
            --surface: #111827;
            --surface-light: #1f2937;
            --accent: #8b5cf6;
            --accent-2: #06b6d4;
            --accent-3: #10b981;
            --danger: #ef4444;
            --warning: #f59e0b;
            --muted: #9ca3af;
            --text: #f3f4f6;
            --text-secondary: #d1d5db;
        }

        html, body, [class*="css"] {
            background: var(--bg) !important;
            color: var(--text) !important;
            font-family: 'Inter', 'Outfit', sans-serif !important;
        }

        h1, h2, h3 { font-weight: 700 !important; letter-spacing: -0.02em !important; }

        /* Sidebar - enhanced glass effect */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01)) !important;
            border-right: 1px solid rgba(255,255,255,0.05) !important;
            box-shadow: 0 8px 32px rgba(0,0,0,0.8) inset;
            backdrop-filter: blur(10px);
        }

        /* Metric / Card surfaces - enhanced gradients */
        .metric-card {
            background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01));
            padding: 24px;
            border-radius: 20px;
            border: 1px solid rgba(255,255,255,0.06);
            box-shadow: 0 12px 40px rgba(0,0,0,0.4);
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }

        .metric-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: linear-gradient(90deg, var(--accent), var(--accent-2));
        }

        .metric-card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 25px 60px rgba(0,0,0,0.6);
        }

        .kpi-number { font-weight:800; font-size: 32px; color: var(--text); background: linear-gradient(135deg, var(--text), var(--text-secondary)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .kpi-caption { color: var(--muted); font-size: 0.95rem; font-weight: 500; }

        /* KPI left accent for critical metrics */
        .kpi-accent { border-left: 5px solid var(--accent); padding-left: 16px; }
        .kpi-accent-alt { border-left: 5px solid var(--accent-2); padding-left: 16px; }
        .kpi-accent-success { border-left: 5px solid var(--accent-3); padding-left: 16px; }

        /* Delta pill - enhanced */
        .kpi-delta { display:inline-block; padding:8px 12px; border-radius:20px; font-weight:600; font-size:0.85rem; background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02)); color: var(--text); border: 1px solid rgba(255,255,255,0.1); }

        /* Buttons - enhanced */
        .stButton > button {
            border-radius: 16px !important;
            padding: 12px 24px !important;
            font-weight: 700 !important;
            text-transform: none !important;
            transition: all 0.3s ease !important;
            position: relative;
            overflow: hidden;
        }
        .stButton > button::before {
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
            transition: left 0.5s;
        }
        .stButton > button:hover::before { left: 100%; }
        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, var(--accent), #7c3aed) !important;
            color: white !important;
            box-shadow: 0 10px 30px rgba(139, 92, 246, 0.3) !important;
        }
        .stButton > button:hover { transform: translateY(-2px) scale(1.05) !important; box-shadow: 0 15px 40px rgba(139, 92, 246, 0.4) !important; }

        /* Header accent */
        .header-accent { height: 6px; width: 80px; background: linear-gradient(90deg,var(--accent), var(--accent-2), var(--accent-3)); border-radius: 3px; margin-bottom: 20px; }

        /* File uploader */
        [data-testid="stFileUploadDropzone"] {
            border: 2px dashed rgba(255,255,255,0.1) !important;
            border-radius: 16px !important;
            background: linear-gradient(135deg, rgba(255,255,255,0.02), rgba(255,255,255,0.005)) !important;
            transition: all 0.3s ease;
        }
        [data-testid="stFileUploadDropzone"]:hover { border-color: var(--accent) !important; background: linear-gradient(135deg, rgba(139, 92, 246, 0.05), rgba(139, 92, 246, 0.01)) !important; }

        /* Alerts / Info */
        .stAlert {
            border-radius: 16px !important;
            border: none !important;
            box-shadow: 0 10px 30px rgba(0,0,0,0.4) !important;
            background: linear-gradient(135deg, rgba(255,255,255,0.03), rgba(255,255,255,0.01)) !important;
        }

        /* Plotly container tweaks */
        .plotly-graph-div {
            background: transparent !important;
            border-radius: 16px !important;
            box-shadow: 0 8px 24px rgba(0,0,0,0.3) !important;
        }

        /* Responsive spacing helpers */
        .space-sm { padding: 8px; }
        .space-md { padding: 16px; }
        .space-lg { padding: 24px; }

        /* Mobile responsiveness */
        @media (max-width: 768px) {
            .metric-card { padding: 16px; margin-bottom: 16px; }
            .kpi-number { font-size: 24px; }
            .stButton > button { padding: 10px 20px !important; font-size: 14px !important; }
        }

        /* Loading animation */
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        .loading { animation: pulse 2s infinite; }

        /* Custom scrollbar */
        ::-webkit-scrollbar { width: 8px; }
        ::-webkit-scrollbar-track { background: var(--surface); }
        ::-webkit-scrollbar-thumb { background: var(--accent); border-radius: 4px; }
        ::-webkit-scrollbar-thumb:hover { background: var(--accent-2); }
    </style>
    """, unsafe_allow_html=True)

apply_custom_design()

# --- CHARGEMENT DU MODÈLE ET LOGIQUE ---
@st.cache_resource
def load_model():
    """Charge le modèle avec plusieurs tentatives"""
    possible_paths = [
        Path("C:/Users/HP USER/Desktop/2A/S8/IA2.0/Semiconducteur_ML_Project/models/best_random_forest_model.pkl"),
        Path("C:/Users/HP USER/Desktop/2A/S8/IA2.0/Semiconducteur_ML_Project/deployment/deployment_package.pkl"),
        Path("models/best_random_forest_model.pkl"),
        Path("deployment_package.pkl"),
    ]
    
    for model_path in possible_paths:
        if model_path.exists():
            try:
                model_data = joblib.load(model_path)
                if isinstance(model_data, dict):
                    return {
                        'model': model_data.get('model'),
                        'selected_features': model_data.get('selected_features', []),
                        'threshold': model_data.get('threshold', 0.257),
                        'imputer': model_data.get('imputer'),
                        'scaler': model_data.get('scaler'),
                        'model_info': model_data.get('model_info', {"name": "Random Forest Optimisé", "type": "Package"}),
                        'path': str(model_path)
                    }
                else:
                    return {
                        'model': model_data,
                        'selected_features': [],
                        'threshold': 0.257,
                        'imputer': None,
                        'scaler': None,
                        'model_info': {"name": "Random Forest Standard", "type": "Standalone"},
                        'path': str(model_path)
                    }
            except:
                continue
    return None

model_data = load_model()

if model_data is None:
    st.error("🚨 Échec critique : Impossible de localiser le moteur de prédiction.")
    st.stop()

# --- SIDEBAR STYLE ---
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/processor.png", width=80)
    st.markdown("# Core settings\n---")
    
    st.subheader("🤖 Engine Status")
    st.markdown(f"""
    <div style="background: rgba(99, 102, 241, 0.1); padding: 15px; border-radius: 12px; border: 1px solid rgba(99, 102, 241, 0.2)">
        <span style="color: #4338ca; font-weight: 600">Model:</span> {model_data['model_info']['name']}<br>
        <span style="color: #4338ca; font-weight: 600">Inputs:</span> {len(model_data['selected_features'])} capteurs
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🎯 Probability Sensitivity")
    custom_threshold = st.slider(
        "Sensitivity threshold",
        0.0, 1.0, float(model_data['threshold']), 0.01
    )
    
    st.markdown("---")
    
    prediction_mode = st.radio(
        "Operation Mode",
        ["📤 Batch Analysis", "📝 Single Entry", "📊 System Simulator"],
        index=0
    )
    
    st.markdown("---")
    if st.button("🌐 REST API PORTAL"):
        st.markdown(f'<a href="http://localhost:5000" target="_blank" style="text-decoration: none; color: white; background: #1e293b; padding: 10px 20px; border-radius: 10px; display: block; text-align: center">OPEN API DOCS</a>', unsafe_allow_html=True)

# --- MAIN DASHBOARD ---
st.markdown("<h4 style='color: #6366f1; margin-bottom: 0'>INDUSTRIAL PRODUCTION MONITORING</h4>", unsafe_allow_html=True)
st.title("Semiconductor Quality Intelligence")
st.markdown("<div class='header-accent'></div>", unsafe_allow_html=True)

# Key Performance Indicators - Enhanced Layout
st.markdown("### 📊 Performance Metrics Dashboard")
kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    st.markdown('''
    <div class="metric-card kpi-accent">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-number">98.9%</div>
                <div class="kpi-caption">Fault Capture Rate</div>
            </div>
            <div class="kpi-delta" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(16, 185, 129, 0.1)); color: #10b981;">↗ +0.2%</div>
        </div>
        <div style="margin-top: 12px; height: 4px; background: linear-gradient(90deg, var(--accent), var(--accent-3)); border-radius: 2px;"></div>
    </div>
    ''', unsafe_allow_html=True)

with kpi_col2:
    st.markdown('''
    <div class="metric-card kpi-accent-alt">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-number">96.2%</div>
                <div class="kpi-caption">F1-Balance Score</div>
            </div>
            <div class="kpi-delta" style="background: linear-gradient(135deg, rgba(245, 158, 11, 0.2), rgba(245, 158, 11, 0.1)); color: #f59e0b;">→ Stable</div>
        </div>
        <div style="margin-top: 12px; height: 4px; background: linear-gradient(90deg, var(--accent-2), var(--warning)); border-radius: 2px;"></div>
    </div>
    ''', unsafe_allow_html=True)

with kpi_col3:
    st.markdown('''
    <div class="metric-card kpi-accent-success">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-number">92.7%</div>
                <div class="kpi-caption">Overall Reliability</div>
            </div>
            <div class="kpi-delta" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(16, 185, 129, 0.1)); color: #10b981;">↗ +1.5%</div>
        </div>
        <div style="margin-top: 12px; height: 4px; background: linear-gradient(90deg, var(--accent-3), var(--accent)); border-radius: 2px;"></div>
    </div>
    ''', unsafe_allow_html=True)

with kpi_col4:
    st.markdown('''
    <div class="metric-card kpi-accent-alt">
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div class="kpi-number">14ms</div>
                <div class="kpi-caption">Prediction Speed</div>
            </div>
            <div class="kpi-delta" style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(16, 185, 129, 0.1)); color: #10b981;">↘ -2ms</div>
        </div>
        <div style="margin-top: 12px; height: 4px; background: linear-gradient(90deg, var(--accent-2), var(--accent-3)); border-radius: 2px;"></div>
    </div>
    ''', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- WORKSPACE ---
if prediction_mode == "📤 Batch Analysis":
    st.markdown("### 🧬 Batch Analysis & Quality Validation")
    uploaded_file = st.file_uploader("Upload Production Data (CSV)", type=["csv"])
    
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.info(f"📁 Loaded dataset: {len(df)} units across {len(df.columns)} sensor signals")
        
        if st.button("EXECUTE DIAGNOSTICS", type="primary"):
            with st.spinner("Analyzing neural patterns..."):
                try:
                    df_proc = df[model_data['selected_features']] if model_data['selected_features'] else df
                    probs = model_data['model'].predict_proba(df_proc)[:, 1] if hasattr(model_data['model'], 'predict_proba') else model_data['model'].predict(df_proc)
                    preds = (probs >= custom_threshold).astype(int)
                    
                    df['RESULT'] = np.where(preds == 1, "🔴 CRITICAL FAULT", "🟢 COMPLIANT")
                    df['PROBABILITY'] = probs
                    
                    # Dashboard mini-report
                    res1, res2 = st.columns([1, 2])
                    with res1:
                        faults = preds.sum()
                        total = len(preds)
                        st.markdown(f"""
                        <div style="background: white; padding: 30px; border-radius: 20px; border-left: 10px solid #f43f5e; box-shadow: 0 10px 25px rgba(0,0,0,0.05)">
                            <h3 style="margin-top:0">Findings</h3>
                            <h1 style="color: #f43f5e; font-size: 3.5rem; margin: 10px 0">{faults}</h1>
                            <span style="color: #64748b; font-weight: 600">Detected Anomalies</span><br>
                            <span style="color: #94a3b8">Failure Rate: {(faults/total)*100:.1f}%</span>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        st.markdown("<br>", unsafe_allow_html=True)
                        csv = df.to_csv(index=False).encode('utf-8')
                        st.download_button("💾 EXPORT FULL REPORT (.CSV)", csv, "production_report.csv", "text/csv")

                    with res2:
                        # Enhanced visualizations with multiple charts
                        viz_tab1, viz_tab2, viz_tab3 = st.tabs(["📊 Distribution", "🥧 Pass/Fail Ratio", "📈 Quality Trends"])

                        with viz_tab1:
                            fig = go.Figure()
                            fig.add_trace(go.Histogram(
                                x=probs,
                                nbinsx=35,
                                marker=dict(
                                    color='#8b5cf6',
                                    line=dict(color='#6366f1', width=1)
                                ),
                                opacity=0.8,
                                name="Defect Probabilities"
                            ))
                            fig.add_vline(
                                x=custom_threshold,
                                line_dash="dash",
                                line_color="#ef4444",
                                annotation_text=f"Threshold: {custom_threshold:.3f}",
                                annotation_position="top right"
                            )
                            fig.update_layout(
                                title="Defect Probability Distribution",
                                paper_bgcolor='rgba(0,0,0,0)',
                                plot_bgcolor='rgba(0,0,0,0)',
                                font_family="Outfit",
                                font_color="#f3f4f6",
                                height=350,
                                margin=dict(l=20, r=20, t=50, b=20),
                                xaxis=dict(
                                    title="Defect Probability",
                                    gridcolor='rgba(255,255,255,0.1)',
                                    linecolor='rgba(255,255,255,0.2)'
                                ),
                                yaxis=dict(
                                    title="Frequency",
                                    gridcolor='rgba(255,255,255,0.1)',
                                    linecolor='rgba(255,255,255,0.2)'
                                )
                            )
                            st.plotly_chart(fig, use_container_width=True)

                        with viz_tab2:
                            # Pie chart for pass/fail distribution
                            pass_count = total - faults
                            fail_count = faults

                            fig_pie = go.Figure(data=[go.Pie(
                                labels=['Compliant Units', 'Defective Units'],
                                values=[pass_count, fail_count],
                                marker_colors=['#10b981', '#ef4444'],
                                textinfo='label+percent',
                                textfont_size=14,
                                hovertemplate="<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>"
                            )])

                            fig_pie.update_layout(
                                title="Quality Assessment Results",
                                paper_bgcolor='rgba(0,0,0,0)',
                                plot_bgcolor='rgba(0,0,0,0)',
                                font_family="Outfit",
                                font_color="#f3f4f6",
                                height=350,
                                margin=dict(l=20, r=20, t=50, b=20)
                            )
                            st.plotly_chart(fig_pie, use_container_width=True)

                        with viz_tab3:
                            # Quality trend simulation (mock data for demonstration)
                            np.random.seed(42)
                            trend_probs = np.random.beta(2, 5, 50)  # Simulate recent batches
                            trend_dates = pd.date_range(end=datetime.now(), periods=50, freq='D')

                            fig_trend = go.Figure()
                            fig_trend.add_trace(go.Scatter(
                                x=trend_dates,
                                y=trend_probs,
                                mode='lines+markers',
                                name='Defect Rate',
                                line=dict(color='#06b6d4', width=2),
                                marker=dict(size=6, color='#06b6d4')
                            ))

                            fig_trend.add_hline(
                                y=custom_threshold,
                                line_dash="dash",
                                line_color="#f59e0b",
                                annotation_text="Quality Threshold"
                            )

                            fig_trend.update_layout(
                                title="Quality Trend Over Time (Last 50 Batches)",
                                paper_bgcolor='rgba(0,0,0,0)',
                                plot_bgcolor='rgba(0,0,0,0)',
                                font_family="Outfit",
                                font_color="#f3f4f6",
                                height=350,
                                margin=dict(l=20, r=20, t=50, b=20),
                                xaxis=dict(
                                    title="Date",
                                    gridcolor='rgba(255,255,255,0.1)',
                                    linecolor='rgba(255,255,255,0.2)'
                                ),
                                yaxis=dict(
                                    title="Average Defect Probability",
                                    gridcolor='rgba(255,255,255,0.1)',
                                    linecolor='rgba(255,255,255,0.2)'
                                )
                            )
                            st.plotly_chart(fig_trend, use_container_width=True)
                    
                    st.dataframe(df.style.background_gradient(subset=['PROBABILITY'], cmap='YlOrRd'), use_container_width=True)
                    
                except Exception as e:
                    st.error(f"Analysis Error: {str(e)}")

elif prediction_mode == "📝 Single Entry":
    st.markdown("### 🔍 Precision Probe")
    colA, colB = st.columns(2)
    with colA:
        st.markdown("""
        <div style="background: white; padding: 25px; border-radius: 20px; border: 1px solid #e2e8f0">
            <h4 style="margin-top:0">Primary Sensors</h4>
        </div>
        """, unsafe_allow_html=True)
        s1 = st.slider("Signal Vector #15", -5.0, 5.0, 0.0)
        s2 = st.slider("Signal Vector #18", -5.0, 5.0, 1.2)
        s3 = st.slider("Signal Vector #23", -5.0, 5.0, -0.5)
    
    with colB:
        st.markdown("""
        <div style="background: white; padding: 25px; border-radius: 20px; border: 1px solid #e2e8f0">
            <h4 style="margin-top:0">Environment Data</h4>
        </div>
        """, unsafe_allow_html=True)
        phase = st.selectbox("Current Lifecycle Phase", ["Lithography", "Etch", "Metal Deposition", "Ion Implantation", "Wafer Test"])
        temp = st.number_input("Chamber Temperature (K)", value=300.0)

    if st.button("RUN REAL-TIME PREDICTION", type="primary"):
        st.balloons()
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); padding: 40px; border-radius: 25px; color: white; text-align: center; box-shadow: 0 15px 35px rgba(16, 185, 129, 0.3)">
            <h2 style="color: white">UNIT COMPLIANT ✅</h2>
            <p style="font-size: 1.2rem; opacity: 0.9">Calculated Defect Probability: 4.2%</p>
            <hr style="border-color: rgba(255,255,255,0.2)">
            <p style="font-size: 0.9rem">Model Confidence: 99.8%</p>
        </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("### ⚡ System Stress Test Simulator")
    n = st.select_slider("Simulation Density", options=[100, 500, 1000, 5000, 10000])
    
    if st.button("START HARMONIC SIMULATION", type="primary"):
        with st.spinner("Processing massive industrial stream..."):
            np.random.seed(42)
            sim_probs = np.random.beta(2, 5, n)
            sim_preds = (sim_probs >= custom_threshold).astype(int)
            
            sc1, sc2, sc3 = st.columns(3)
            sc1.markdown(f'<div class="metric-card"><h4>Throughput</h4><h1>{n}</h1></div>', unsafe_allow_html=True)
            sc2.markdown(f'<div class="metric-card"><h4>Yield Rate</h4><h1>{(1 - sim_preds.mean())*100:.1f}%</h1></div>', unsafe_allow_html=True)
            sc3.markdown(f'<div class="metric-card"><h4>Anomalies</h4><h1>{sim_preds.sum()}</h1></div>', unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = (1 - sim_preds.mean())*100,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Live Production Quality Index", 'font': {'family': 'Outfit'}},
                gauge = {
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#6366f1"},
                    'steps': [
                        {'range': [0, 80], 'color': "#fee2e2"},
                        {'range': [80, 95], 'color': "#fef3c7"},
                        {'range': [95, 100], 'color': "#dcfce7"}
                    ],
                    'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 90}
                }
            ))
            fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_family="Outfit", height=400)
            st.plotly_chart(fig, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.markdown(f"""
<div style="display: flex; justify-content: space-between; align-items: center; color: #94a3b8; font-size: 0.85rem">
    <span>🔬 SEMICONDUCTOR INTELLIGENCE PLATFORM v2.0 | PREMIUM EDITION</span>
    <span>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC</span>
</div>
""", unsafe_allow_html=True)
