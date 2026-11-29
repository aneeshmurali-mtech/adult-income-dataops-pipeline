
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path
from sklearn.ensemble import RandomForestClassifier

# Directories
DATA_DIR = Path("data")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

print("\nStarting Exploratory Data Analysis...")

# --------------------------------------------------
# 1. Load and clean dataset
# --------------------------------------------------

df = pd.read_csv(DATA_DIR / "adult.csv")

# Remove whitespace and convert '?' to missing values
df = df.replace(r"^\s*\?\s*$", pd.NA, regex=True)

# Standardize income labels (remove trailing periods)
df["income"] = df["income"].astype(str).str.strip().str.rstrip(".")

# Identify numerical and categorical columns
numerical_columns = df.select_dtypes(
    include="number"
).columns.tolist()

categorical_columns = [
    col for col in df.select_dtypes(include="object").columns
    if col != "income"
]

# Impute missing values for analysis
for col in numerical_columns:
    df[col] = df[col].fillna(df[col].median())

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# --------------------------------------------------
# 2. Correlation analysis
# --------------------------------------------------

correlation = df[numerical_columns].corr()

correlation.to_csv(OUTPUT_DIR / "correlation_matrix.csv")

plt.figure(figsize=(10, 7))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "correlation_heatmap.png")
plt.close()

# --------------------------------------------------
# 3. Univariate analysis
# --------------------------------------------------

# Income distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="income")
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Number of Individuals")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "income_distribution.png")
plt.close()

# Age distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="age", bins=30, kde=True)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "age_distribution.png")
plt.close()

# --------------------------------------------------
# 4. Binning - Group individuals by age
# --------------------------------------------------

df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 25, 35, 45, 55, 65, 100],
    labels=[
        "18-25", "26-35", "36-45",
        "46-55", "56-65", "66+"
    ],
    include_lowest=True
)

age_distribution = df["age_group"].value_counts(
    sort=False
).rename_axis("age_group").reset_index(name="count")

age_distribution.to_csv(
    OUTPUT_DIR / "age_group_distribution.csv",
    index=False
)

# --------------------------------------------------
# 5. Bivariate analysis
# --------------------------------------------------

# Age group vs income
plt.figure(figsize=(9, 5))
sns.countplot(
    data=df,
    x="age_group",
    hue="income"
)
plt.title("Income Distribution Across Age Groups")
plt.xlabel("Age Group")
plt.ylabel("Number of Individuals")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "income_by_age_group.png")
plt.close()

# Working hours vs income
plt.figure(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="income",
    y="hours-per-week"
)
plt.title("Working Hours Across Income Groups")
plt.xlabel("Income")
plt.ylabel("Hours Per Week")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "hours_by_income.png")
plt.close()

# Education vs proportion earning >50K
education_income = (
    df.assign(high_income=(df["income"] == ">50K").astype(int))
    .groupby("education", observed=True)["high_income"]
    .mean()
    .sort_values(ascending=False)
)

education_income.to_csv(
    OUTPUT_DIR / "education_income_analysis.csv",
    header=["high_income_proportion"]
)

plt.figure(figsize=(11, 6))
education_income.plot(kind="bar")
plt.title("Proportion of Individuals Earning >50K by Education")
plt.xlabel("Education")
plt.ylabel("Proportion Earning >50K")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "education_vs_income.png")
plt.close()

# --------------------------------------------------
# 6. Encoding categorical features
# --------------------------------------------------

# Encode target: <=50K = 0, >50K = 1
y = (df["income"] == ">50K").astype(int)

# One-hot encode categorical features
X = pd.get_dummies(
    df.drop(columns=["income"]),
    columns=categorical_columns + ["age_group"],
    drop_first=True,
    dtype=int
)

# Save encoded feature names
pd.DataFrame({
    "encoded_feature": X.columns
}).to_csv(
    OUTPUT_DIR / "encoded_feature_names.csv",
    index=False
)

# --------------------------------------------------
# 7. Feature importance
# --------------------------------------------------

# Use a reproducible sample to keep execution efficient
sample_size = min(20000, len(X))

X_sample = X.sample(
    n=sample_size,
    random_state=42
)

y_sample = y.loc[X_sample.index]

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=12,
    random_state=42,
    n_jobs=-1
)

model.fit(X_sample, y_sample)

importance = pd.DataFrame({
    "feature": X.columns,
    "importance": model.feature_importances_
}).sort_values(
    by="importance",
    ascending=False
)

importance.to_csv(
    OUTPUT_DIR / "feature_importance.csv",
    index=False
)

# Visualize top 15 important features
top_features = importance.head(15).sort_values(
    by="importance"
)

plt.figure(figsize=(10, 7))
sns.barplot(
    data=top_features,
    x="importance",
    y="feature"
)
plt.title("Top 15 Important Features")
plt.xlabel("Feature Importance")
plt.ylabel("Feature")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "feature_importance.png")
plt.close()

# --------------------------------------------------
# 8. Save EDA summary
# --------------------------------------------------

with open(OUTPUT_DIR / "eda_summary.txt", "w") as file:
    file.write("EXPLORATORY DATA ANALYSIS SUMMARY\n")
    file.write("=================================\n")
    file.write(f"Dataset shape: {df.shape}\n")
    file.write(f"Income categories: {df['income'].nunique()}\n")
    file.write(f"Numerical features: {len(numerical_columns)}\n")
    file.write(f"Categorical features: {len(categorical_columns)}\n")
    file.write(f"Encoded feature count: {X.shape[1]}\n")
    file.write(f"Feature importance sample size: {sample_size}\n")
    file.write("Correlation analysis: Completed\n")
    file.write("Binning: Age groups\n")
    file.write("Encoding: One-hot encoding\n")
    file.write("Feature importance: Random Forest\n")
    file.write("EDA status: Successful\n")

# --------------------------------------------------
# 9. Display concise summary
# --------------------------------------------------

print(f"Dataset analyzed: {len(df)} records")
print(f"Numerical features: {len(numerical_columns)}")
print(f"Categorical features: {len(categorical_columns)}")
print(f"Income categories: {df['income'].nunique()}")
print(f"Encoded features: {X.shape[1]}")
print(f"Feature importance sample: {sample_size} records")
print(f"EDA reports and charts saved in: {OUTPUT_DIR}")

print("\nExploratory Data Analysis completed successfully!")