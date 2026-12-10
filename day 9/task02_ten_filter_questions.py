
import pandas as pd
from pathlib import Path

# Load student dataset
DATA_FILE = Path(__file__).parent / "students.csv"
df = pd.read_csv(DATA_FILE)

# Task 2: Answer 10 filtering questions

# Q1. Find CSE students with Maths marks above 80
print("\nQ1. CSE students with Maths above 80:")
print(df[(df["Department"] == "CSE") & (df["Maths"] > 80)])

# Q2. Find all CSE students
print("\nQ2. All CSE students:")
print(df[df["Department"] == "CSE"])

# Q3. Find students with Maths marks above 80
print("\nQ3. Maths marks above 80:")
print(df[df["Maths"] > 80])

# Q4. Find female students
print("\nQ4. Female students:")
print(df[df["Gender"] == "Female"])

# Q5. Find students from Chennai
print("\nQ5. Students from Chennai:")
print(df[df["City"] == "Chennai"])

# Q6. Find students with Maths marks between 60 and 90
print("\nQ6. Maths marks between 60 and 90:")
print(df[df["Maths"].between(60, 90)])

# Q7. Find CSE and ECE students
print("\nQ7. CSE and ECE students:")
print(df[df["Department"].isin(["CSE", "ECE"])])

# Q8. Find students with Science marks above 80
print("\nQ8. Science marks above 80:")
print(df[df["Science"] > 80])

# Q9. Find students from Chennai with Maths above 70
print("\nQ9. Chennai students with Maths above 70:")
print(df[(df["City"] == "Chennai") & (df["Maths"] > 70)])

# Q10. Find students whose Maths marks are below 60
print("\nQ10. Maths marks below 60:")
print(df[df["Maths"] < 60])
