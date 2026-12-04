def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


assert factorial(5) == 120
assert fibonacci(6) == 8

print(factorial(5))
print(fibonacci(6))