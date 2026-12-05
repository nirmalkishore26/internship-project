class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print("Deposited:", amount)
        else:
            print("Amount must be positive")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
        elif amount > self._balance:
            print("Insufficient funds")
        else:
            self._balance -= amount
            print("Withdrawn:", amount)

    def __str__(self):
        return f"{self.owner}: Balance = {self._balance}"


account = BankAccount("Asha", 1000)

account.deposit(500)
account.withdraw(200)
account.withdraw(2000)

print(account)