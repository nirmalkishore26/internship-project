
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Read cleaned dataset
df = pd.read_csv(BASE_DIR / "clean.csv")

print("CLEANED STUDENT DATA")
print(df)

# Department-wise statistics
department_summary = df.groupby("department").agg(
    total_students=("student_id", "count"),
    average_age=("age", "mean"),
    average_marks=("marks", "mean"),
    highest_marks=("marks", "max"),
    lowest_marks=("marks", "min")
).round(2)

print("\nDEPARTMENT-WISE SUMMARY")
print(department_summary)

# Save summary
department_summary.to_csv(BASE_DIR / "department_summary.csv")

print("\nTask 2 completed successfully!")
