def marks_stats(marks):
    return {
        "average": sum(marks) / len(marks),
        "highest": max(marks),
        "lowest": min(marks)
    }

print(marks_stats([80, 90, 70, 85]))