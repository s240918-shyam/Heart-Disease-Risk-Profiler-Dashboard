
import pandas as pd
import os

print("=" * 50)
print(" HEART DISEASE RISK PROFILER ")
print(" DATASET CHECKING ")
print("=" * 50)

# Step 1: Check current folder
print("\n1. CHECKING PROJECT FOLDER")

print("Current Location:", os.getcwd())

# Step 2: Check CSV files
print("\n2. AVAILABLE CSV FILES")

files = os.listdir()

csv_files = [file for file in files if file.endswith(".csv")]

for file in csv_files:
    print("-", file)

# Step 3: Select dataset
print("\n3. LOADING DATASET")

if "dataset.csv" in csv_files:
    file_path = "dataset.csv"
elif "heart.csv" in csv_files:
    file_path = "heart.csv"
else:
    print("ERROR: No CSV dataset found!")
    exit()

data = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("File Name:", file_path)

# Step 4: Display first 5 rows
print("\n4. FIRST 5 ROWS")
print(data.head())

# Step 5: Dataset dimensions
print("\n5. DATASET SHAPE")
print("Rows:", data.shape[0])
print("Columns:", data.shape[1])

# Step 6: Column names
print("\n6. COLUMN NAMES")
for column in data.columns:
    print("-", column)

# Step 7: Dataset information
print("\n7. DATASET INFORMATION")
data.info()

# Step 8: Missing values
print("\n8. MISSING VALUES")
print(data.isnull().sum())

# Step 9: Duplicate records
print("\n9. DUPLICATE RECORDS")
print("Duplicates:", data.duplicated().sum())

# Step 10: Statistical information
print("\n10. STATISTICAL SUMMARY")
print(data.describe())

print("\n" + "=" * 50)
print(" DATASET CHECKING COMPLETED SUCCESSFULLY!")
print("=" * 50)
