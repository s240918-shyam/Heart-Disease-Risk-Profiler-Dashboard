
import pandas as pd

# Step 1: Load dataset
data = pd.read_csv("heart.csv")

print("Original Dataset Shape:", data.shape)

# Step 2: Check missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Step 3: Remove duplicate rows
data = data.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Shape:", data.shape)

# Step 4: Handle missing values
for column in data.columns:
    if data[column].isnull().any():

        if pd.api.types.is_numeric_dtype(data[column]):
            data[column] = data[column].fillna(
                data[column].median()
            )
        else:
            data[column] = data[column].fillna(
                data[column].mode()[0]
            )

# Step 5: Check missing values again
print("\nMissing Values After Cleaning:")
print(data.isnull().sum())

# Step 6: Save cleaned dataset
data.to_csv("cleaned_heart.csv", index=False)

print("\nCleaned Dataset Shape:", data.shape)

print("\nData Cleaning Completed Successfully!")
print("Saved as cleaned_heart.csv")
