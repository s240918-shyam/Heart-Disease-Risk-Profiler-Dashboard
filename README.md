# Heart Disease Risk Profiler Dashboard

A Streamlit dashboard for exploring the UCI Heart Disease dataset, comparing selected patient measurements with dataset statistics, and evaluating baseline classification models.

## Project structure

```text
heart_disease_risk_profiler/
├── app.py
├── requirements.txt
├── README.md
├── heart_dashboard/
│   ├── __init__.py
│   ├── data.py
│   ├── modeling.py
│   └── ui.py
├── pages/
│   ├── 1_Exploratory_Analysis.py
│   ├── 2_Patient_Profile.py
│   ├── 3_Model_Evaluation.py
│   └── 4_Risk_Estimate.py
└── data/
    └── README.txt
```

## Run on Ubuntu

Open Terminal and run these commands from the extracted project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

If virtual environment creation fails on Ubuntu, install the venv package first:

```bash
sudo apt update
sudo apt install python3-venv
```

## Dataset and target

The application retrieves UCI Machine Learning Repository dataset ID 45 using `ucimlrepo`. An internet connection is required on first load. The original target `num` is converted to a binary outcome for this dashboard: 0 remains 0; values greater than 0 become 1. Rows without a target are excluded.

Source: https://archive.ics.uci.edu/dataset/45/heart+disease

## Method notes

- Missing predictor values are imputed within each model pipeline.
- Categorical-coded variables are one-hot encoded.
- Numeric variables are median-imputed and standardized for the logistic regression pipeline.
- Models are compared on a stratified hold-out test split with a fixed random seed.
- The patient profile page compares values with statistics from the loaded dataset only.

## Important limitation

This is an academic and educational demonstration, not a medical device, diagnostic tool, or clinical decision-support system. Dataset means are not universal healthy ranges. The dataset is relatively small and historical; model outputs should not guide medical decisions.
