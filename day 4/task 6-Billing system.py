items = [
    {"item": "Pen", "price": 10, "qty": 2},
    {"item": "Book", "price": 50, "qty": 3},
    {"item": "Pencil", "price": 5, "qty": 4}
]

total = sum(item["price"] * item["qty"] for item in items)

print("Total bill:", total)