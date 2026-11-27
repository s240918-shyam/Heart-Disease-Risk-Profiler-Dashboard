import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)
from .data import TARGET, feature_columns, categorical_columns

def build_preprocessor(X):
    cats = [c for c in categorical_columns(X) if c in X.columns]
    nums = [c for c in X.columns if c not in cats]
    transformers = []
    if nums:
        numeric_pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ])
        transformers.append(("numeric", numeric_pipe, nums))
    if cats:
        categorical_pipe = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ])
        transformers.append(("categorical", categorical_pipe, cats))
    return ColumnTransformer(transformers=transformers, remainder="drop")

def model_definitions():
    return {
        "Logistic Regression": LogisticRegression(
            max_iter=3000, class_weight="balanced", random_state=42
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=350, min_samples_leaf=2, class_weight="balanced",
            random_state=42, n_jobs=-1
        ),
        "Extra Trees": ExtraTreesClassifier(
            n_estimators=350, min_samples_leaf=2, class_weight="balanced",
            random_state=42, n_jobs=-1
        ),
    }

def evaluate_models(df, test_size=0.2):
    X = df[feature_columns(df)].copy()
    y = df[TARGET].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    results = []
    fitted = {}
    predictions = {}
    for name, estimator in model_definitions().items():
        pipeline = Pipeline([
            ("preprocessor", build_preprocessor(X_train)),
            ("classifier", estimator),
        ])
        pipeline.fit(X_train, y_train)
        pred = pipeline.predict(X_test)
        proba = pipeline.predict_proba(X_test)[:, 1]
        metrics = {
            "Model": name,
            "Accuracy": accuracy_score(y_test, pred),
            "Precision": precision_score(y_test, pred, zero_division=0),
            "Recall": recall_score(y_test, pred, zero_division=0),
            "F1-score": f1_score(y_test, pred, zero_division=0),
            "ROC-AUC": roc_auc_score(y_test, proba),
        }
        results.append(metrics)
        fitted[name] = pipeline
        predictions[name] = {
            "predicted": pred,
            "probability": proba,
            "actual": y_test,
            "confusion": confusion_matrix(y_test, pred, labels=[0, 1]),
            "report": classification_report(y_test, pred, zero_division=0),
        }
    results_df = pd.DataFrame(results).sort_values("ROC-AUC", ascending=False)
    return results_df, fitted, predictions, X_train, X_test, y_train, y_test

def fit_selected_model(df, model_name):
    X = df[feature_columns(df)].copy()
    y = df[TARGET].astype(int)
    estimator = model_definitions()[model_name]
    pipeline = Pipeline([
        ("preprocessor", build_preprocessor(X)),
        ("classifier", estimator),
    ])
    pipeline.fit(X, y)
    return pipeline
