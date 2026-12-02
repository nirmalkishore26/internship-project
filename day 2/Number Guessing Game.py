
import random

secret_number = random.randint(1, 20)
attempts = 5

print("Guess a number between 1 and 20")

while attempts > 0:
    guess = int(input("Your guess: "))

    if guess == secret_number:
        print("Correct! You won!")
        break
    elif guess < secret_number:
        print("Too low! Try higher.")
    else:
        print("Too high! Try lower.")

    attempts -= 1
    print("Attempts left:", attempts)

if attempts == 0:
    print("Game over!")
    print("The number was:", secret_number)
