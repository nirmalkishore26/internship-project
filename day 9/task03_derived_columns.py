
import pandas as pd
from pathlib import Path

# Load dataset
DATA_FILE = Path(__file__).parent / "students.csv"
df = pd.read_csv(DATA_FILE)

# Calculate percentage
subjects = ["Maths", "Science", "English"]
df["Percentage"] = df[subjects].mean(axis=1)

# Assign grades
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Calculate pass/fail
df["Result"] = (
    df[subjects].ge(40).all(axis=1)
    .map({True: "Pass", False: "Fail"})
)

print("Student Results:")
print(df[["Name", "Percentage", "Grade", "Result"]])
