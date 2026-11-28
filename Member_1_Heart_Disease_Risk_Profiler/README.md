# Member 1 — Dataset Preparation & Exploratory Data Analysis

Project: **Heart Disease Risk Profiler**

This package contains Member 1's work only:
- Load the UCI heart-disease CSV dataset
- Inspect columns, data types, missing values and duplicates
- Clean the dataset and save a cleaned CSV
- Generate basic exploratory graphs and a text summary

**Machine-learning model training/prediction is Member 2's responsibility** and is not included here.

## 1. Folder setup

Place your downloaded UCI CSV file inside `dataset/` and name it `heart.csv`.

```text
Member_1_Heart_Disease_Risk_Profiler/
├── dataset/
│   └── heart.csv              # Put your downloaded dataset here
├── preprocessing/
│   └── data_cleaning.py
├── outputs/                   # Generated reports, CSV and charts
├── data_analysis.py
├── requirements.txt
└── README.md
```

## 2. Install packages

Open a terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
```

## 3. Run the preprocessing

```bash
python preprocessing/data_cleaning.py
```

By default it reads `dataset/heart.csv` and creates:
- `outputs/cleaned_heart.csv`
- `outputs/data_quality_report.txt`

## 4. Run exploratory data analysis

```bash
python data_analysis.py
```

It creates charts in `outputs/` and `outputs/eda_summary.txt`.

## 5. Dataset notes

UCI heart-disease datasets can have different column names and target encodings.
The scripts inspect the available columns and try common target names (`target`,
`num`, `HeartDisease`, `heart_disease`, `output`). Check the printed report and
confirm the target column matches the dataset supplied by your college.

For the classic Cleveland UCI dataset, `?` values are treated as missing.
No dataset is bundled in this ZIP; add the exact CSV/reference dataset supplied
for your project before running the scripts.
