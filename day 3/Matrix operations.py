
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Row sums
for row in matrix:
    print("Row sum:", sum(row))

# Column sums
for col in range(len(matrix[0])):
    total = sum(matrix[row][col] for row in range(len(matrix)))
    print("Column sum:", total)

# Transpose
transpose = [
    [matrix[row][col] for row in range(len(matrix))]
    for col in range(len(matrix[0]))
]

print("Transpose:", transpose)
