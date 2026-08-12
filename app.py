"""
AI-Powered Smart E-Commerce Revenue & Profit System.
Main Streamlit Entry Point & Application Router.
"""

import streamlit as st
import config
from utils.session_state import init_session_state, get_state
from ui.components import inject_custom_css, render_step_indicator
from ui.views.view_ingestion import render_ingestion_view
from ui.views.view_feature_prep import render_feature_prep_view
from ui.views.view_model_training import render_model_training_view
from ui.views.view_prediction import render_prediction_view

# Page Config
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state="expanded"
)

# Initialize Session State & Inject Styling
init_session_state()
inject_custom_css()

from ui.views.view_risk_whatif import render_risk_whatif_view
from ui.views.view_optimization import render_optimization_view
from ui.views.view_decision_support import render_decision_support_view

# Header Section
st.title("📊 AI-Powered E-Commerce Revenue & Profit Optimization System")
st.caption("End-to-End Decision Support System: Machine Learning, Neural Networks & Financial Optimization")

# Sidebar Navigation & System Information
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/analytics.png", width=64)
    st.markdown("### ⚙️ System Controls")
    
    current_step = get_state("current_step", "UPLOAD DATASET")
    st.info(f"**Current Pipeline Step:**\n\n`{current_step}`")
    
    dataset_payload = get_state("dataset_payload")
    if dataset_payload and dataset_payload.is_valid:
        st.markdown("---")
        st.markdown("### 📊 Active Dataset Metadata")
        meta = dataset_payload.metadata
        st.text(f"File: {meta['filename']}")
        st.text(f"Rows: {meta['num_rows']:,} | Cols: {meta['num_cols']}")
        st.text(f"Hash: {meta['hash_id'][:10]}...")

    st.markdown("---")
    st.markdown("### 🛡️ System Info")
    st.caption("Engine: Python 3.11+ | PyTorch | XGBoost")
    st.caption(f"Metric: `{config.MODEL_SELECTION_METRIC.upper()}`")

from ui.views.view_executive_dashboard import render_executive_dashboard

# Render Stage 20 Executive Business Decision Support Dashboard
render_executive_dashboard()
