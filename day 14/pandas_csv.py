
import os
import subprocess
import sys

try:
    import pandas as pd  # type: ignore
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas"])
    import pandas as pd  # type: ignore

file_path = os.path.join(os.path.dirname(__file__), "students.csv")

# Load CSV file
df = pd.read_csv(file_path)

print("CSV Data:")
print(df)

# Query Python students
print("\nStudents enrolled in Python:")
print(df[df["course"] == "Python"])

# Query SQL students
print("\nStudents enrolled in SQL:")
print(df[df["course"] == "SQL"])
