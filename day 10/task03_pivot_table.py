
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Read cleaned dataset
df = pd.read_csv(BASE_DIR / "clean.csv")

# Create pivot table
pivot = pd.pivot_table(
    df,
    index="department",
    columns="gender",
    values="marks",
    aggfunc="mean"
).round(2)

print("AVERAGE MARKS BY DEPARTMENT AND GENDER")
print(pivot)

# Save pivot table
pivot.to_csv(BASE_DIR / "pivot_table.csv")

print("\nTask 3 completed successfully!")
