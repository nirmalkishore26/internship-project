
import csv
from pathlib import Path

FILE_PATH = Path(__file__).parent / "expenses.csv"


def add_expense(name, amount, category):
    file_exists = FILE_PATH.exists()

    with open(FILE_PATH, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["name", "amount", "category"])

        writer.writerow([name, amount, category])

    print("Expense added successfully!")


def show_expenses():
    if not FILE_PATH.exists():
        print("No expenses found.")
        return

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        total = 0

        for row in reader:
            print(row)
            total += float(row["amount"])

    print("Total expenses:", total)


if __name__ == "__main__":
    add_expense("Lunch", 150, "Food")
    add_expense("Bus", 40, "Travel")
    show_expenses()
