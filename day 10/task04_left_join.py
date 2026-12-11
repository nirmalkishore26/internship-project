
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(BASE_DIR / "clean.csv")

# Department information
department_info = pd.DataFrame({
    "department": ["CSE", "ECE", "MECH"],
    "department_head": ["Dr. Kumar", "Dr. Priya", "Dr. Ravi"],
    "building": ["Block A", "Block B", "Block C"]
})

# Perform left join
result = pd.merge(
    df,
    department_info,
    on="department",
    how="left"
)

print("LEFT JOIN RESULT")
print(result)

result.to_csv(BASE_DIR / "students_with_department.csv", index=False)

print("\nTask 4 completed successfully!")
