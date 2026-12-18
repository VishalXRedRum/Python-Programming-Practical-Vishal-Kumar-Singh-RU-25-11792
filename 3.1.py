# Name: Vishal Kumar Singh  Roll No: RU-25-11792 Unit: 3  Question: 3.1
# Multi-account banking application

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, account_no, balance=0):
        self._account_no = account_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def valid_account(number):
        return number.isdigit() and len(number) == 5

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append(f"Deposit: {amount}")
        else:
            print("Amount must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append(f"Withdraw: {amount}")
        else:
            print("Invalid amount or insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.withdraw(amount)
            other.deposit(amount)
            self.history.append(f"Transfer to {other._account_no}: {amount}")
        else:
            print("Transfer failed")

    def show(self):
        print(self._account_no, "Balance:", self.__balance, "History:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show all 6.Update rate 7.Exit")
    choice = input("Choice: ")
    if choice == "1":
        number = input("5-digit account number: ")
        if BankAccount.valid_account(number) and number not in accounts:
            accounts[number] = BankAccount(number, float(input("Opening balance: ")))
        else:
            print("Invalid or existing account number")
    elif choice in ("2", "3"):
        number = input("Account number: ")
        if number in accounts:
            amount = float(input("Amount: "))
            accounts[number].deposit(amount) if choice == "2" else accounts[number].withdraw(amount)
        else:
            print("Account not found")
    elif choice == "4":
        sender = input("Sender account: ")
        receiver = input("Receiver account: ")
        if sender in accounts and receiver in accounts:
            accounts[sender].transfer(accounts[receiver], float(input("Amount: ")))
        else:
            print("Account not found")
    elif choice == "5":
        for account in accounts.values():
            account.show()
        print("Total accounts:", BankAccount.total_accounts)
    elif choice == "6":
        BankAccount.update_interest_rate(float(input("New interest rate: ")))
        print("Interest rate:", BankAccount.interest_rate)
    elif choice == "7":
        break
    else:
        print("Invalid choice")
