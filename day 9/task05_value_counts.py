
import pandas as pd
from pathlib import Path

# Load dataset
DATA_FILE = Path(__file__).parent / "students.csv"
df = pd.read_csv(DATA_FILE)

# Analyse categorical columns
categorical_columns = ["Department", "Gender", "City"]

for column in categorical_columns:
    print(f"\n--- {column} ---")

    print("\nValue Counts:")
    print(df[column].value_counts())

    print("\nUnique Values:")
    print(df[column].unique())

    print("\nNumber of Unique Values:")
    print(df[column].nunique())
