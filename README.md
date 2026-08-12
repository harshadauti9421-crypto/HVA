# 📊 AI-Powered Smart E-Commerce Revenue & Profit Optimization System

An executive AI decision engine for product revenue and net profit prediction, risk assessment, interactive what-if simulation, price/discount optimization, and commercial launch decision support.

---

## 🌟 Executive Overview & Key Features

- **Automated Ingestion & Schema Alignment**: Ingests commercial datasets (`CSV`, `XLSX`, `XLS`) and maps columns dynamically.
- **Leak-Free Preprocessing Pipeline**: Built with Scikit-Learn `ColumnTransformer` & `Pipeline` supporting numeric/categorical imputation, standard scaling, and one-hot encoding with `handle_unknown="ignore"`.
- **Multi-Model Predictive Engine**:
  - **Multiple Linear Regression (MLR)** with coefficient analysis
  - **XGBoost Regressor** with L1/L2 regularization & early stopping
  - **Deep Feedforward Neural Network (DFFNN)** in TensorFlow/Keras with BatchNorm, Dropout, EarlyStopping, and ReduceLROnPlateau
- **Isolated Validation & Evaluation**: Automated champion model selection based on highest Validation R² and lowest RMSE/MAE.
- **Explainable AI (SHAP)**: Feature attribution with SHAP Tree/Linear/Kernel explainers and automated Permutation Importance fallback, formatted in non-causal executive language.
- **Multi-Dimensional Risk Engine**: 6 risk category assessments (Profit, Pricing, Marketing, Inventory, Return, Shipping) rated `LOW`, `MEDIUM`, or `HIGH` with quantitative reasons.
- **Interactive What-If Scenario Analysis**: Real-time stress testing across 10 operational parameters.
- **Constrained Price & Profit Optimization**: Grid search optimization under pricing, discount, margin %, and ad budget bounds labeled *"MODEL-BASED ESTIMATE"*.
- **Business Recommendation & Decision Score**: Contextual action recommendations, a 0–100 composite index score, and rule-based commercial launch decisions (`🟢 LAUNCH PRODUCT`, `🟡 LAUNCH AFTER OPTIMIZATION`, `🔴 DO NOT LAUNCH`).
- **Unified Executive Business Dashboard**: Built with Streamlit and Plotly (no raw data frames, python code, or ML lab clutter).

---

## 📁 Final Project Architecture

```text
ecommerce_revenue_profit_system/
├── app.py                      # Main Streamlit Entry Point App
├── config.py                   # System Configuration & Pathlib Settings
├── requirements.txt            # Python Package Dependencies
├── README.md                   # Project Documentation
├── .gitignore                  # Git Exclusion Rules (Tracks sample dataset)
├── .env.example                # Environment Variable Template
├── data/
│   └── sample_ecommerce.csv    # Sample Commercial E-Commerce Dataset
├── core/                       # Core Analytical & Predictive Modules
│   ├── data_loader.py          # Data Ingestion & Hash Tracking
│   ├── data_validator.py       # Quality Checks & Health Diagnostics
│   ├── column_mapper.py        # Dynamic Schema Column Mapping
│   ├── feature_engineer.py     # Safe Business Metric Derivatives
│   ├── leakage_detector.py     # Target Leakage Isolation Engine
│   ├── preprocessor.py         # Sklearn Preprocessing Pipeline
│   ├── evaluator.py            # Model Metrics & Champion Selection
│   ├── predictor.py            # Production Single & Batch Predictor
│   ├── explainer.py            # SHAP & Permutation Feature Importance
│   ├── risk_engine.py          # 6-Category Risk Evaluation Engine
│   ├── what_if_engine.py       # Interactive What-If Scenario Stress-Testing
│   ├── optimizer.py            # Constrained Price/Discount Optimizer
│   ├── decision_engine.py      # Business Recommendations & Decision Score
│   └── models/                 # Model Definitions & Trainer
│       ├── base_model.py       # Abstract Base Model Class
│       ├── mlr_model.py        # Multiple Linear Regression Class
│       ├── xgboost_model.py    # XGBoost Regressor Class
│       ├── dffnn_model.py      # Deep Neural Network Keras Class
│       └── model_trainer.py    # Multi-Model Trainer & Evaluator
├── ui/                         # Streamlit User Interface
│   ├── components.py           # Reusable Executive Metric Cards & Headers
│   └── views/                  # Executive Dashboard View Engine
│       └── view_executive_dashboard.py # Unified 15-Section Executive Dashboard
├── utils/                      # Helper Utilities
│   ├── logger.py               # Custom System Logger
│   └── session_state.py        # Streamlit Session State Management
├── models/                     # Saved Model Artifacts (.joblib & .keras)
├── outputs/                    # Exported Reports & Visualizations
└── tests/                      # 54 Automated Unit Tests (100% Coverage)
```

---

## 🛠️ Installation & Local Setup

### 1. Clone Repository
```bash
git clone https://github.com/your-username/ecommerce-revenue-profit-system.git
cd ecommerce-revenue-profit-system
```

### 2. Create & Activate Virtual Environment

#### Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🚀 Running the Application Locally

Run the Streamlit application using:
```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`.

---

## 🧪 Running Automated Unit Tests

To run the full 54-test suite across all pipeline stages:
```bash
python -m unittest discover -s tests -p "test_*.py"
```

---

## ☁️ Streamlit Community Cloud Deployment Guide

1. **Push Code to GitHub**:
   Ensure all changes are committed and pushed to your public/private GitHub repository.

2. **Connect to Streamlit Community Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io/).
   - Sign in with your GitHub account.

3. **Deploy New App**:
   - Click **"New App"**.
   - Select your Repository, Branch (`main`), and set **Main file path** to `app.py`.
   - Click **"Deploy!"**.

4. **Environment Settings**:
   No external API keys or secrets are required. The system runs self-contained out of the box using the included sample catalog data or uploaded datasets.

---

## 📄 License
Commercial Business Decision System — All Rights Reserved.
