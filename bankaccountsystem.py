class BankAccount:
    def _init_(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def check_balance(self):
        print("Current Balance:", self.balance)


# --- Input ---
name = input("Enter account holder name: ")
balance = int(input("Enter initial balance: "))

# Object create
acc = BankAccount(name, balance)

while True:
    print("\n1.Deposit  2.Withdraw  3.Check Balance  4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = int(input("Enter deposit amount: "))
        acc.deposit(amount)

    elif choice == 2:
        amount = int(input("Enter withdraw amount: "))
        acc.withdraw(amount)

    elif choice == 3:
        acc.check_balance()

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
