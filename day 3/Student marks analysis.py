
marks = [78, 90, 65, 95, 82, 90]

average = sum(marks) / len(marks)

print("Average:", average)
print("Highest:", max(marks))
print("Lowest:", min(marks))

above_average = [
    mark for mark in marks
    if mark > average
]

print("Above average:", above_average)

top_three = sorted(marks, reverse=True)[:3]

print("Top 3:", top_three)
