
import sqlite3

conn = sqlite3.connect("school.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM students")

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
