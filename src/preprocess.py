
import pandas as pd
from sklearn.preprocessing import StandardScaler
from pathlib import Path

# Define project directories
DATA_DIR = Path("data")
OUTPUT_DIR = Path("outputs")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("\nStarting data preprocessing...")

# 1. Load dataset
df = pd.read_csv(DATA_DIR / "adult.csv")

original_shape = df.shape
print(f"Dataset loaded: {original_shape[0]} records, {original_shape[1]} columns")

# 2. Convert '?' into actual missing values
df.replace("?", pd.NA, inplace=True)

# 3. Identify numerical and categorical columns
numerical_columns = df.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_columns = df.select_dtypes(
    include=["object"]
).columns.tolist()

# 4. Record missing values before imputation
missing_before = df.isnull().sum()

total_missing_before = int(missing_before.sum())

missing_before.to_csv(
    OUTPUT_DIR / "missing_values_before.csv",
    header=["missing_count"]
)

# 5. Impute numerical columns using median
for column in numerical_columns:
    df[column] = df[column].fillna(df[column].median())

# 6. Impute categorical columns using mode
for column in categorical_columns:
    df[column] = df[column].fillna(df[column].mode()[0])

# 7. Normalize numerical columns
scaler = StandardScaler()

df[numerical_columns] = scaler.fit_transform(
    df[numerical_columns]
)

# 8. Generate summary statistics
summary = df.describe(include="all").T

summary.to_csv(OUTPUT_DIR / "summary_statistics.csv")

# 9. Record data types
df.dtypes.astype(str).to_csv(
    OUTPUT_DIR / "data_types.csv",
    header=["data_type"]
)

# 10. Verify missing values after imputation
missing_after = df.isnull().sum()

missing_after.to_csv(
    OUTPUT_DIR / "missing_values_after.csv",
    header=["missing_count"]
)

total_missing_after = int(missing_after.sum())

# 11. Save processed dataset
df.to_csv(DATA_DIR / "adult_processed.csv", index=False)

# 12. Save preprocessing execution summary
with open(OUTPUT_DIR / "preprocessing_summary.txt", "w") as file:
    file.write("DATA PREPROCESSING SUMMARY\n")
    file.write("==========================\n")
    file.write(f"Original dataset shape: {original_shape}\n")
    file.write(f"Numerical columns: {len(numerical_columns)}\n")
    file.write(f"Categorical columns: {len(categorical_columns)}\n")
    file.write(f"Missing values before imputation: {total_missing_before}\n")
    file.write(f"Missing values after imputation: {total_missing_after}\n")
    file.write("Numerical imputation: Median\n")
    file.write("Categorical imputation: Mode\n")
    file.write("Normalization: StandardScaler\n")
    file.write("Preprocessing status: Successful\n")

# 13. Display concise execution summary
print(f"Missing values before imputation: {total_missing_before}")
print(f"Missing values after imputation: {total_missing_after}")
print(f"Numerical columns normalized: {len(numerical_columns)}")
print(f"Categorical columns imputed: {len(categorical_columns)}")
print(f"Processed dataset saved: {DATA_DIR / 'adult_processed.csv'}")
print(f"Detailed reports saved: {OUTPUT_DIR}")
print("\nData preprocessing completed successfully!")
