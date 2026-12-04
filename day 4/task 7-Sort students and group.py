from collections import defaultdict

students = [
    {"name": "Asha", "marks": 85, "department": "CSE"},
    {"name": "Ravi", "marks": 90, "department": "ECE"},
    {"name": "Priya", "marks": 75, "department": "CSE"}
]

# Sort by marks
sorted_students = sorted(
    students,
    key=lambda student: student["marks"],
    reverse=True
)

print(sorted_students)

# Group by department
groups = defaultdict(list)

for student in students:
    groups[student["department"]].append(student["name"])

print(dict(groups))