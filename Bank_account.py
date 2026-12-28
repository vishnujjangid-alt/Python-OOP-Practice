class Atm:

    def __init__(self):
        self.pin = ""
        self.balance = 0

        self.menu()

    def menu(self):

        while True:

            user_input = input("""
            ===== ATM MENU =====

            1. Enter 1 to Create PIN
            2. Enter 2 to Change PIN
            3. Enter 3 to Deposit
            4. Enter 4 to Withdraw
            5. Enter 5 to Check Balance
            6. Enter 6 to Exit

            Enter your choice: 
            """)

            if user_input == "1":
                self.Create_pin()

            elif user_input == "2":
                self.Change_pin()

            elif user_input == "3":
                self.Deposit()

            elif user_input == "4":
                self.withdraw()

            elif user_input == "5":
                self.check_balance()

            elif user_input == "6":
                print("Thank you for using ATM!")
                break

            else:
                print("Invalid choice!")


    def Create_pin(self):

        if self.pin != "":
            print("PIN already exists!")
            return

        new_pin = input("Enter your PIN: ")

        if len(new_pin) != 4 or not new_pin.isdigit():
            print("PIN must contain exactly 4 digits!")
        else:
            self.pin = new_pin
            print("PIN is successfully created")


    def Change_pin(self):

        if self.pin == "":
            print("Please create PIN first!")
            return

        old_pin = input("Enter old PIN: ")

        if old_pin == self.pin:

            new_pin = input("Enter new PIN: ")

            if new_pin == old_pin:
                print("New PIN cannot be same as old PIN!")

            elif len(new_pin) != 4 or not new_pin.isdigit():
                print("PIN must contain exactly 4 digits!")

            else:
                self.pin = new_pin
                print("PIN change successful")

        else:
            print("Invalid Old PIN!")


    def Deposit(self):

        if self.pin == "":
            print("Please create PIN first!")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:

            amount = int(input("Enter the amount: "))

            if amount > 0:
                self.balance += amount
                print("Deposit Successful")
                print("Current Balance:", self.balance)

            else:
                print("Amount must be greater than 0!")

        else:
            print("Invalid PIN!")


    def withdraw(self):

        if self.pin == "":
            print("Please create PIN first!")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:

            amount = int(input("Enter the amount: "))

            if amount <= 0:
                print("Amount must be greater than 0!")

            elif amount <= self.balance:
                self.balance -= amount
                print("Withdraw Successful")
                print("Remaining Balance:", self.balance)

            else:
                print("Insufficient Balance!")

        else:
            print("Invalid PIN!")


    def check_balance(self):

        if self.pin == "":
            print("Please create PIN first!")
            return

        temp = input("Enter your PIN: ")

        if temp == self.pin:
            print("Your Balance is:", self.balance)

        else:
            print("Invalid PIN!")


obj = Atm()
