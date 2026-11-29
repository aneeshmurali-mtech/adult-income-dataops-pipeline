import pandas as pd
from ucimlrepo import fetch_ucirepo

# Download Adult Census Income dataset
adult = fetch_ucirepo(id=2)

# Combine features and target
df = pd.concat(
    [adult.data.features, adult.data.targets],
    axis=1
)

# Save locally
df.to_csv("data/adult.csv", index=False)

print("Dataset downloaded successfully!")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nFirst five rows:")
print(df.head())