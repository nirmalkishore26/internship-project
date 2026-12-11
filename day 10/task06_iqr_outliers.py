
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "clean.csv")

# Calculate quartiles
Q1 = df["marks"].quantile(0.25)
Q3 = df["marks"].quantile(0.75)

# Calculate IQR
IQR = Q3 - Q1

# Calculate outlier limits
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

# Identify outliers
outliers = df[
    (df["marks"] < lower_limit) |
    (df["marks"] > upper_limit)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)

print("\nDETECTED OUTLIERS")
print(outliers[["student_id", "name", "marks"]])

outliers.to_csv(BASE_DIR / "marks_outliers.csv", index=False)

print("\nTask 6 completed successfully!")
