
n = int(input("Enter limit: "))

is_prime = [True] * (n + 1)

if n >= 0:
    is_prime[0] = False

if n >= 1:
    is_prime[1] = False

for p in range(2, int(n ** 0.5) + 1):
    if is_prime[p]:
        for multiple in range(p * p, n + 1, p):
            is_prime[multiple] = False

for number in range(2, n + 1):
    if is_prime[number]:
        print(number)
