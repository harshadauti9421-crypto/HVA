"""
Configuration module for AI-Powered Smart E-Commerce Revenue & Profit System.
Provides dataset-agnostic, environment-safe, pathlib-based configuration settings.
"""

import os
from pathlib import Path
from typing import Dict, List, Any

# -----------------------------------------------------------------------------
# 1. Base & Directory Paths (Pathlib based, relative to project root)
# -----------------------------------------------------------------------------
BASE_DIR: Path = Path(__file__).resolve().parent

DATA_DIR: Path = BASE_DIR / "data"
MODEL_DIR: Path = BASE_DIR / "models"
OUTPUT_DIR: Path = BASE_DIR / "outputs"
LOG_DIR: Path = BASE_DIR / "logs"

# Ensure runtime directories exist dynamically
for directory in [DATA_DIR, MODEL_DIR, OUTPUT_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# 2. File Format & Ingestion Settings
# -----------------------------------------------------------------------------
SUPPORTED_FILE_EXTENSIONS: List[str] = [".csv", ".xlsx", ".xls"]
MAX_UPLOAD_SIZE_MB: int = 200

# -----------------------------------------------------------------------------
# 3. Model Training & Data Splitting Configuration
# -----------------------------------------------------------------------------
RANDOM_STATE: int = 42

# Train / Validation / Test Ratios (Must sum to 1.0)
TRAIN_RATIO: float = 0.70
VALIDATION_RATIO: float = 0.15
TEST_RATIO: float = 0.15

# Primary model selection metric options: 'r2', 'rmse', 'mae', 'mape'
MODEL_SELECTION_METRIC: str = "r2"

# Data Leakage Detection Thresholds
LEAKAGE_CORRELATION_THRESHOLD: float = 0.99  # Correlation near 1.0 signals potential target leakage

# -----------------------------------------------------------------------------
# 4. Neural Network (DFFNN) Hyperparameters Configuration
# -----------------------------------------------------------------------------
DFFNN_CONFIG: Dict[str, Any] = {
    "epochs": 100,
    "batch_size": 32,
    "learning_rate": 0.001,
    "hidden_layers": [64, 32, 16],
    "activation": "relu",
    "dropout_rate": 0.2,
    "early_stopping_patience": 10,
    "validation_split": 0.2
}

# -----------------------------------------------------------------------------
# 5. XGBoost Hyperparameters Configuration
# -----------------------------------------------------------------------------
XGBOOST_CONFIG: Dict[str, Any] = {
    "n_estimators": 100,
    "max_depth": 6,
    "learning_rate": 0.1,
    "subsample": 0.8,
    "colsample_bytree": 0.8,
    "random_state": RANDOM_STATE
}

# -----------------------------------------------------------------------------
# 6. Constrained Optimization Limits
# -----------------------------------------------------------------------------
OPTIMIZATION_LIMITS: Dict[str, Any] = {
    "max_price_adjustment_pct": 50.0,    # Max allowed price change % (-50% to +50%)
    "min_price_adjustment_pct": -50.0,
    "max_discount_pct": 40.0,             # Max allowed discount %
    "min_discount_pct": 0.0,
    "max_marketing_budget_increase": 2.0, # Max multiplier on marketing budget
    "min_marketing_budget_increase": 0.5,
    "max_optimization_iterations": 500,
    "solver_tolerance": 1e-6
}

# -----------------------------------------------------------------------------
# 7. Business Decision Score Component Weights
# Composite Score (0 - 100) calculation parameters
# -----------------------------------------------------------------------------
BUSINESS_SCORE_WEIGHTS: Dict[str, float] = {
    "model_accuracy_weight": 0.40,    # Weight given to model performance (R2 / accuracy)
    "profit_margin_weight": 0.35,     # Weight given to profit margin health
    "risk_penalty_weight": 0.25       # Weight penalizing prediction variance / downside risk
}

# -----------------------------------------------------------------------------
# 8. UI Theme & System Constants
# -----------------------------------------------------------------------------
APP_TITLE: str = "AI-Powered E-Commerce Revenue & Profit Optimization System"
PAGE_ICON: str = "📊"
LAYOUT: str = "wide"
