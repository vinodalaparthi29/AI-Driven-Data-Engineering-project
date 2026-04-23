# config.py — Central configuration for thresholds, weights, and paths

import os

# ── Paths ──────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODELS_DIR = os.path.join(BASE_DIR, "models")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

SAMPLE_INPUT = os.path.join(DATA_DIR, "sample_input.csv")
TRAINING_DATA = os.path.join(DATA_DIR, "training_data.csv")
RF_MODEL_PATH = os.path.join(MODELS_DIR, "recommender_rf.pkl")
OUTPUT_JSON = os.path.join(OUTPUTS_DIR, "recommendations.json")

# ── Missing Value Thresholds ────────────────────────────────────────────────
MISSING_LOW = 0.05       # < 5%  → drop rows
MISSING_MID = 0.30       # 5–30% → impute
# > 30% → flag for column removal

# ── Outlier Detection ───────────────────────────────────────────────────────
IQR_MULTIPLIER = 1.5
ISOLATION_FOREST_CONTAMINATION = 0.05   # treat 5% as anomalies
OUTLIER_HIGH_RATIO = 0.05               # > 5% outliers → Winsorize

# ── Skewness Threshold ──────────────────────────────────────────────────────
SKEW_THRESHOLD = 1.0     # abs skewness > 1.0 → flag

# ── Duplicate Detection ─────────────────────────────────────────────────────
FUZZY_THRESHOLD = 0.85   # string similarity score for near-duplicates

# ── DQS Weights (must sum to 1.0) ──────────────────────────────────────────
DQS_WEIGHTS = {
    "missing":    0.30,
    "outlier":    0.25,
    "type":       0.20,
    "duplicate":  0.15,
    "skew":       0.10,
}

# ── Encoding Thresholds ─────────────────────────────────────────────────────
LOW_CARDINALITY_MAX = 10   # <= 10 unique → OneHotEncoder
# > 10 unique → LabelEncoder

# ── Pipeline flags ──────────────────────────────────────────────────────────
HAS_DOWNSTREAM_ML = True   # set True if data feeds an ML model (affects recs)
DQS_ALERT_THRESHOLD = 60   # DQS below this triggers alert
