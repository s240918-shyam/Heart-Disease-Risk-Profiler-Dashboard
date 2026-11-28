

import pandas as pd
from sklearn.preprocessing import StandardScaler

print("=" * 50)
print(" HEART DISEASE RISK PROFILER ")
print(" DATA PREPROCESSING ")
print("=" * 50)

# Step 1: Load cleaned dataset
data = pd.read_csv("cleaned_heart.csv")

print("\n1. ORIGINAL DATASET")
print("Rows:", data.shape[0])
print("Columns:", data.shape[1])

# Step 2: Display original data
print("\n2. FIRST 5 RECORDS")
print(data.head())

# Step 3: Separate target column
target = data["num"]

# Step 4: Separate input features
features = data.drop("num", axis=1)

print("\n3. INPUT FEATURES")
print(features.columns.tolist())

print("\nTarget column: num")

# Step 5: Select numerical columns
numeric_columns = features.select_dtypes(
    include=["number"]
).columns

# Step 6: Apply StandardScaler
scaler = StandardScaler()

features[numeric_columns] = scaler.fit_transform(
    features[numeric_columns]
)

# Step 7: Add original target column
features["num"] = target

# Step 8: Display processed dataset
print("\n4. PROCESSED DATASET")
print(features.head())

# Step 9: Check target values
print("\n5. ORIGINAL TARGET VALUES")
print(features["num"].value_counts().sort_index())

# Step 10: Check final shape
print("\n6. FINAL DATASET SHAPE")
print(features.shape)

# Step 11: Save processed dataset
features.to_csv("processed_heart.csv", index=False)

print("\n7. FILE SAVED SUCCESSFULLY")
print("Filename: processed_heart.csv")

print("\n" + "=" * 50)
print(" DATA PREPROCESSING COMPLETED!")
print("=" * 50)
