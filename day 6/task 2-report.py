import csv

students = []

with open("report.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        students.append({
            "name": row["name"],
            "marks": int(row["marks"])
        })

count = len(students)

average = sum(s["marks"] for s in students) / count

topper = max(students, key=lambda s: s["marks"])

print("Total students:", count)
print("Average marks:", average)
print("Topper:", topper["name"])
print("Topper marks:", topper["marks"])

with open("report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "marks"]
    )

    writer.writeheader()
    writer.writerows(students)

print("report.csv created!")