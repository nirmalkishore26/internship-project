
import pandas as pd
import numpy as np
from pathlib import Path

# Get the current folder location
BASE_DIR = Path(__file__).resolve().parent

# Load the messy dataset
df = pd.read_csv(BASE_DIR / "messy_students.csv")

print("ORIGINAL DATASET")
print(df.head())

# 1. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Clean string columns
df["name"] = df["name"].str.strip().str.title()

df["department"] = (
    df["department"].str.strip().str.upper()
)

df["gender"] = (
    df["gender"].str.strip().str.title()
)

df["city"] = (
    df["city"].str.strip().str.title()
)

# 4. Convert data types
df["age"] = pd.to_numeric(df["age"], errors="coerce")

df["marks"] = pd.to_numeric(df["marks"], errors="coerce")

# 5. Convert dates
dates = df["join_date"].astype("string").str.strip()
iso = dates.str.match(r"^\d{4}-\d{2}-\d{2}$", na=False)

parsed = pd.Series(pd.NaT, index=df.index, dtype="datetime64[ns]")

parsed.loc[iso] = pd.to_datetime(
    dates.loc[iso], format="%Y-%m-%d", errors="coerce"
)

parsed.loc[~iso] = pd.to_datetime(
    dates.loc[~iso], format="mixed",
    dayfirst=True, errors="coerce"
)

df["join_date"] = parsed

# 6. Handle invalid marks
df.loc[~df["marks"].between(0, 100), "marks"] = np.nan

# 7. Fill missing values
for col in ["age", "marks"]:
    df[col] = df[col].fillna(
        df.groupby("department")[col].transform("median")
    )
    df[col] = df[col].fillna(df[col].median())

df["gender"] = df["gender"].fillna("Unknown")
df["city"] = df["city"].fillna("Unknown")

# 8. Remove duplicate student IDs
df = df.drop_duplicates(subset=["student_id"], keep="first")

# 9. Save cleaned dataset
df.to_csv(BASE_DIR / "clean.csv", index=False)

# 10. Display final results
print("\nCLEANED DATASET")
print(df.head(10))

print("\nFINAL MISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE STUDENT IDs")
print(df["student_id"].duplicated().sum())

print("\nTask 1 completed successfully!")
