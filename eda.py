
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("cleaned_heart.csv")

sns.set_theme(style="whitegrid")

# Create one figure with 5 graphs
fig, axes = plt.subplots(2, 3, figsize=(18, 10))

# 1. Age Distribution
sns.histplot(data=data, x="age", bins=20, kde=True, ax=axes[0, 0])
axes[0, 0].set_title("Age Distribution")

# 2. Gender Distribution
sns.countplot(data=data, x="sex", ax=axes[0, 1])
axes[0, 1].set_title("Gender Distribution")

# 3. Heart Disease Distribution
sns.countplot(data=data, x="num", ax=axes[0, 2])
axes[0, 2].set_title("Heart Disease Distribution")

# 4. Cholesterol Distribution
sns.histplot(data=data, x="chol", bins=20, kde=True, ax=axes[1, 0])
axes[1, 0].set_title("Cholesterol Distribution")

# 5. Correlation Heatmap
sns.heatmap(data.corr(numeric_only=True), annot=True,
            cmap="coolwarm", ax=axes[1, 1])
axes[1, 1].set_title("Correlation Heatmap")

# Hide empty sixth plot
axes[1, 2].axis("off")

plt.tight_layout()

# Save all graphs in one image
plt.savefig("heart_disease_analysis.png", dpi=300)

plt.show()

print("All graphs created successfully!")
print("Saved as heart_disease_analysis.png")
