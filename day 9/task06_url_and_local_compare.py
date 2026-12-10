
import pandas as pd
from pathlib import Path

# Dataset URL
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"

# Load dataset from URL
url_df = pd.read_csv(url)

print("URL Dataset:")
print(url_df.head())

# Save local copy
folder = Path(__file__).parent
local_file = folder / "iris_local.csv"

url_df.to_csv(local_file, index=False)

# Load local dataset
local_df = pd.read_csv(local_file)

# Compare datasets
print("\nURL Dataset Shape:", url_df.shape)
print("Local Dataset Shape:", local_df.shape)

print("\nColumn Names:")
print(url_df.columns.tolist())

print("\nColumns Identical:",
      url_df.columns.equals(local_df.columns))

print("\nDatasets Identical:",
      url_df.equals(local_df))
