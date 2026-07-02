class ATM:
    def __init__(self, password, balance):
        self.password = password
        self.balance = balance
        self.logged_in = False

    def login(self, password):
        if not self.logged_in and password == self.password:
            self.logged_in = True
            return "Login Successful"
        return "Login Failed"

    def logout(self):
        if self.logged_in:
            self.logged_in = False
            return "Logged Out"
        return "You are not logged in"

    def deposit(self, amount):
        if not self.logged_in:
            return "Please login first"

        self.balance += amount
        return f"Deposit Successful. Balance = {self.balance}"

    def withdraw(self, amount):
        if not self.logged_in:
            return "Please login first"

        if amount > self.balance:
            return "Insufficient Balance"

        self.balance -= amount
        return f"Withdrawal Successful. Balance = {self.balance}"

    def check_balance(self):
        if not self.logged_in:
            return "Please login first"

        return f"Current Balance = {self.balance}"


# ---------------- Main Program ---------------- #

password = input("Set ATM Password: ")
balance = int(input("Enter Initial Balance: "))

atm = ATM(password, balance)

while True:
    print("\n1. Login")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Balance")
    print("5. Logout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        pwd = input("Enter Password: ")
        print(atm.login(pwd))

    elif choice == "2":
        amount = int(input("Enter Amount: "))
        print(atm.deposit(amount))

    elif choice == "3":
        amount = int(input("Enter Amount: "))
        print(atm.withdraw(amount))

    elif choice == "4":
        print(atm.check_balance())

    elif choice == "5":
        print(atm.logout())

    elif choice == "6":
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid Choice")