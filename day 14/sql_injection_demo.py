
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "school.db")
conn = sqlite3.connect(db_path)

# Vulnerable query
print("SQL Injection Demonstration")

username = "' OR '1'='1"

query = "SELECT * FROM students WHERE name = '" + username + "'"

print("\nVulnerable SQL:")
print(query)

result = conn.execute(query).fetchall()

print("\nVulnerable Query Result:")
print(result)

# Safe query using parameterized SQL
print("\nSafe Query using Parameters:")

safe_query = "SELECT * FROM students WHERE name = ?"

result = conn.execute(safe_query, (username,)).fetchall()

print(result)

conn.close()
