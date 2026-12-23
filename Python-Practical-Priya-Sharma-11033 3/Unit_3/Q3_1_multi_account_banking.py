# Name: Priya Sharma
# Roll Number: 11033
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected by convention
        self.owner = owner
        self.__balance = float(opening_balance)  # name-mangled private attribute
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {opening_balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Transaction declined: insufficient funds.")
        else:
            self.__balance -= amount
            self.history.append(f"Withdrew {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer declined: invalid amount or insufficient funds.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def display(self):
        print(f"Owner: {self.owner} | Account: {self._account_number} "
              f"| Balance: Rs. {self.__balance:.2f}")

accounts = {}

while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
    print("5.Display accounts 6.Update interest rate 7.History 0.Exit")
    choice = input("Choose: ")

    if choice == "0":
        break
    elif choice == "1":
        number = input("Account number (6-12 digits): ")
        if number in accounts:
            print("Account already exists.")
            continue
        try:
            owner = input("Account holder name: ")
            balance = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, owner, balance)
            print("Account created.")
        except ValueError as error:
            print("Error:", error)
    elif choice in {"2", "3"}:
        number = input("Account number: ")
        if number not in accounts:
            print("Account not found.")
            continue
        try:
            amount = float(input("Amount: "))
            if choice == "2":
                accounts[number].deposit(amount)
            else:
                accounts[number].withdraw(amount)
        except ValueError:
            print("Enter a valid amount.")
    elif choice == "4":
        sender = input("From account: ")
        receiver = input("To account: ")
        if sender in accounts and receiver in accounts and sender != receiver:
            try:
                accounts[sender].transfer(accounts[receiver],
                                          float(input("Amount: ")))
            except ValueError:
                print("Enter a valid amount.")
        else:
            print("Check both account numbers.")
    elif choice == "5":
        for account in accounts.values():
            account.display()
        print("Total accounts:", BankAccount.total_accounts)
    elif choice == "6":
        try:
            BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
            print("Interest rate updated to", BankAccount.interest_rate)
        except ValueError as error:
            print("Error:", error)
    elif choice == "7":
        number = input("Account number: ")
        if number in accounts:
            print(*accounts[number].history, sep="\n")
        else:
            print("Account not found.")
    else:
        print("Invalid choice.")
