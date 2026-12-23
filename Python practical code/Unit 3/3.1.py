# Name:Vicky Sao
# Roll No: RU-25-10713
# Unit: 3
# Question: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, account_no, name, balance):
        self.__balance = balance
        self._account_no = account_no
        self.name = name
        self.history = []

        BankAccount.total_accounts += 1

    # Static method
    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) == 10

    # Deposit
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Amount Deposited Successfully")
        else:
            print("Invalid Amount")

    # Withdraw
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance or Invalid Amount")

    # Transfer
    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))

            print("Transfer Successful")
        else:
            print("Transfer Failed")

    # Display balance
    def show_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self._account_no)
        print("Balance:", self.__balance)

    # Transaction history
    def show_history(self):
        print("\nTransaction History:")
        for item in self.history:
            print(item)

    # Class method
    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated:", rate)


# Main Program
accounts = {}

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        acc_no = input("Enter 10 digit account number: ")

        if not BankAccount.validate_account(acc_no):
            print("Invalid Account Number")
            continue

        if acc_no in accounts:
            print("Account already exists")
            continue

        name = input("Enter name: ")
        balance = float(input("Enter opening balance: "))

        if balance < 0:
            print("Invalid Balance")
            continue

        accounts[acc_no] = BankAccount(acc_no, name, balance)

        print("Account Created Successfully")

    elif choice == "2":

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[acc_no].deposit(amount)
        else:
            print("Account Not Found")

    elif choice == "3":

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[acc_no].withdraw(amount)
        else:
            print("Account Not Found")

    elif choice == "4":

        sender = input("Enter sender account: ")
        receiver = input("Enter receiver account: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter amount: "))
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account Not Found")

    elif choice == "5":

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].show_balance()
        else:
            print("Account Not Found")

    elif choice == "6":

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].show_history()
        else:
            print("Account Not Found")

    elif choice == "7":

        rate = float(input("Enter new interest rate: "))
        if rate >= 0:
            BankAccount.update_interest(rate)
        else:
            print("Invalid Rate")

    elif choice == "8":

        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "9":

        print("Thank You!")
        break

    else:
        print("Invalid Choice")