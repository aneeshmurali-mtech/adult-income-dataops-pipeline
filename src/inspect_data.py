
import pandas as pd

# Load dataset
df = pd.read_csv("data/adult.csv")

# Basic information
print("\n--- DATASET OVERVIEW ---")
print("Shape:", df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Adult dataset may represent missing values using '?'
print("\n--- UNKNOWN VALUES (?) ---")
print((df.astype(str).apply(
    lambda col: col.str.strip() == "?"
)).sum())

print("\n--- SUMMARY STATISTICS ---")
print(df.describe(include="all").T)