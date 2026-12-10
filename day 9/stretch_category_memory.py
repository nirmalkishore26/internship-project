
import pandas as pd
from pathlib import Path

# Load dataset
DATA_FILE = Path(__file__).parent / "students.csv"
df = pd.read_csv(DATA_FILE)

# Memory usage before conversion
before = df["Department"].memory_usage(deep=True)

print("Before Conversion:")
print("Data Type:", df["Department"].dtype)
print("Memory Usage:", before, "bytes")

# Convert to category
df["Department"] = df["Department"].astype("category")

# Memory usage after conversion
after = df["Department"].memory_usage(deep=True)

print("\nAfter Conversion:")
print("Data Type:", df["Department"].dtype)
print("Memory Usage:", after, "bytes")

print("\nMemory Saved:", before - after, "bytes")
