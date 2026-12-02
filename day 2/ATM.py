
balance = 1000

while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter your choice: ")

    match choice:
        case "1":
            print("Balance:", balance)

        case "2":
            amount = int(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Deposit successful")
            else:
                print("Invalid amount")

        case "3":
            amount = int(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= balance:
                balance -= amount
                print("Withdrawal successful")
            else:
                print("Insufficient balance or invalid amount")

        case "4":
            print("Thank you for using the ATM!")
            break

        case _:
            print("Invalid choice")
