
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Create data dictionary
data_dictionary = {
    "student_id": "Unique identification number of each student",
    "name": "Full name of the student",
    "department": "Department of the student",
    "gender": "Gender of the student",
    "city": "City where the student lives",
    "age": "Age of the student in years",
    "marks": "Marks obtained by the student",
    "join_date": "Date when the student joined"
}

# Convert dictionary into DataFrame
dictionary_df = pd.DataFrame(
    list(data_dictionary.items()),
    columns=["Column Name", "Description"]
)

print("DATA DICTIONARY")
print(dictionary_df)

# Save as CSV
dictionary_df.to_csv(
    BASE_DIR / "data_dictionary.csv",
    index=False
)

# Save as Markdown
with open(BASE_DIR / "data_dictionary.md", "w", encoding="utf-8") as file:
    file.write("# Student Dataset - Data Dictionary\n\n")
    file.write("| Column Name | Description |\n")
    file.write("|---|---|\n")

    for column, description in data_dictionary.items():
        file.write(f"| {column} | {description} |\n")

print("\nTask 7 completed successfully!")
