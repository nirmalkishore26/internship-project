
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "clean.csv")

# Create age groups
df["age_group"] = pd.cut(
    df["age"],
    bins=[0, 21, 23, 100],
    labels=["Young", "Middle", "Senior"],
    include_lowest=True
)

print("STUDENTS WITH AGE GROUPS")
print(df[["name", "age", "age_group"]])

# Count students in each age group
age_summary = df["age_group"].value_counts().sort_index()

print("\nAGE GROUP SUMMARY")
print(age_summary)

age_summary.to_csv(BASE_DIR / "age_group_summary.csv")

df.to_csv(BASE_DIR / "students_with_age_groups.csv", index=False)

print("\nTask 5 completed successfully!")
