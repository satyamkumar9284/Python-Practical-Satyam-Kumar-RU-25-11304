# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 3 | Question: 3.1
# Multi-account banking application demonstrating encapsulation and class methods.

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        self._account_number = account_number  # protected convention
        self.owner = owner
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Account opened with Rs.{opening_balance:.2f}"]
        BankAccount.total_accounts += 1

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
            print("Deposit must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance (overdraft blocked).")
            return
        self.__balance -= amount
        self.transaction_history.append(f"Withdrew Rs.{amount:.2f}")

    def transfer(self, receiver, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: insufficient balance or invalid amount.")
            return
        self.__balance -= amount
        receiver.__balance += amount
        self.transaction_history.append(f"Transferred Rs.{amount:.2f} to {receiver.owner}")
        receiver.transaction_history.append(f"Received Rs.{amount:.2f} from {self.owner}")

    def display(self):
        print(f"{self.owner} | A/C {self._account_number} | Balance: Rs.{self.__balance:.2f}")

    def show_history(self):
        for entry in self.transaction_history:
            print("-", entry)

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Display 6.History 7.Update interest 0.Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    try:
        if choice == "1":
            number = input("6-12 digit account number: ").strip()
            if number in accounts:
                print("Account already exists.")
                continue
            owner = input("Owner name: ")
            opening = float(input("Opening balance: "))
            accounts[number] = BankAccount(number, owner, opening)
            print("Account created.")
        elif choice in {"2", "3", "4", "5", "6"}:
            number = input("Account number: ").strip()
            if number not in accounts:
                print("Account not found.")
                continue
            acc = accounts[number]
            if choice == "2":
                acc.deposit(float(input("Amount: ")))
            elif choice == "3":
                acc.withdraw(float(input("Amount: ")))
            elif choice == "4":
                receiver_no = input("Receiver account number: ").strip()
                if receiver_no not in accounts:
                    print("Receiver not found.")
                else:
                    acc.transfer(accounts[receiver_no], float(input("Amount: ")))
            elif choice == "5":
                acc.display()
            else:
                acc.show_history()
        elif choice == "7":
            BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
            print("Interest rate:", BankAccount.interest_rate)
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)

print("Total accounts created:", BankAccount.total_accounts)
