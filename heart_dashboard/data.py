from functools import lru_cache
import pandas as pd
import numpy as np
from ucimlrepo import fetch_ucirepo

TARGET = "heart_disease"
CATEGORICAL_CANDIDATES = [
    "sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal"
]
FEATURE_LABELS = {
    "age": "Age (years)",
    "sex": "Sex code",
    "cp": "Chest pain type",
    "trestbps": "Resting blood pressure (mm Hg)",
    "chol": "Serum cholesterol (mg/dl)",
    "fbs": "Fasting blood sugar > 120 mg/dl",
    "restecg": "Resting ECG",
    "thalach": "Maximum heart rate",
    "exang": "Exercise-induced angina",
    "oldpeak": "ST depression (oldpeak)",
    "slope": "ST segment slope",
    "ca": "Major vessels (0–3)",
    "thal": "Thalassemia category",
}

@lru_cache(maxsize=1)
def load_uci_data():
    """Fetch the official UCI Heart Disease dataset (repository ID 45)."""
    dataset = fetch_ucirepo(id=45)
    features = dataset.data.features.copy()
    targets = dataset.data.targets.copy()
    if targets is None or targets.empty:
        raise ValueError("The UCI repository response did not include target data.")
    target = pd.to_numeric(targets.iloc[:, 0], errors="coerce")
    frame = features.copy()
    frame[TARGET] = np.where(target.isna(), np.nan, (target > 0).astype(float))
    return frame

def prepare_dataset(frame):
    df = frame.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]
    if TARGET not in df.columns:
        # Accept the original UCI target name when a locally exported file is used.
        if "num" in df.columns:
            target = pd.to_numeric(df.pop("num"), errors="coerce")
            df[TARGET] = np.where(target.isna(), np.nan, (target > 0).astype(float))
        else:
            raise ValueError("Target column not found. Expected 'num' or 'heart_disease'.")
    df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")
    df = df.dropna(subset=[TARGET])
    df[TARGET] = (df[TARGET] > 0).astype(int)
    for col in df.columns:
        if col != TARGET:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(axis=1, how="all")
    return df.reset_index(drop=True)

def feature_columns(df):
    return [c for c in df.columns if c != TARGET]

def categorical_columns(df):
    return [c for c in CATEGORICAL_CANDIDATES if c in df.columns]

def display_label(column):
    return FEATURE_LABELS.get(column, column.replace("_", " ").title())

def dataset_summary(df):
    return {
        "records": len(df),
        "features": len(feature_columns(df)),
        "positive_rate": float(df[TARGET].mean() * 100),
        "missing_cells": int(df[feature_columns(df)].isna().sum().sum()),
    }
