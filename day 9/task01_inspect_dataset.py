
import pandas as pd
from pathlib import Path

# Load dataset from the same folder
DATA_FILE = Path(__file__).parent / "students.csv"

df = pd.read_csv(DATA_FILE)

print("First five rows:")
print(df.head())

print("\nDataset information:")
df.info()

print("\nNumeric summary:")
print(df.describe())
