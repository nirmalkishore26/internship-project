
import pandas as pd
from pathlib import Path

# Load dataset
DATA_FILE = Path(__file__).parent / "students.csv"
df = pd.read_csv(DATA_FILE)

# Calculate percentage
subjects = ["Maths", "Science", "English"]
df["Percentage"] = df[subjects].mean(axis=1)

# Find top 5 and bottom 5
top_5 = df.sort_values(
    by="Percentage", ascending=False
).head(5)

bottom_5 = df.sort_values(
    by="Percentage", ascending=True
).head(5)

print("Top 5 Students:")
print(top_5)

print("\nBottom 5 Students:")
print(bottom_5)

# Export CSV files
folder = Path(__file__).parent

top_5.to_csv(folder / "top_5_students.csv", index=False)
bottom_5.to_csv(folder / "bottom_5_students.csv", index=False)

print("\nCSV files exported successfully!")
