class BankAccount:
    def __init__(self, initial_bal=0):
        self.bal = initial_bal

    def deposit(self, amount):
        if amount > 0:
            self.bal += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.bal:
            print("Insufficient balance! Withdrawal denied.")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        else:
            self.bal -= amount
            print(f"Withdrew: {amount}")

    def show_balance(self):
        print(f"Current Balance: {self.bal}"}

