import random


class Atm:

    def __init__(self, pin):
        self.__pin = pin
        self.__balance = 0
        self._menu()

    def get_pin(self):
        return self.__pin

    def set_pin(self, new_pin):

        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            print("PIN changed successfully")
        else:
            print("PIN must be exactly 4 digits")

    def _menu(self):

        while True:

            user_input = input("""
            ==========================
                 ATM MENU
            ==========================

            1. Deposit
            2. Withdraw
            3. Check Balance
            4. Change PIN
            5. Exit

            Enter your choice: """)

            if user_input == "1":
                self.deposit()

            elif user_input == "2":
                self.withdraw()

            elif user_input == "3":
                self.check_balance()

            elif user_input == "4":
                old_pin = input("Enter old PIN: ")

                if old_pin == self.__pin:
                    new_pin = input("Enter new PIN: ")
                    self.set_pin(new_pin)
                else:
                    print("Invalid old PIN")

            elif user_input == "5":
                print("Thank you! Goodbye.")
                break

            else:
                print("Invalid choice")

    def deposit(self):

        temp = input("Enter your PIN: ")

        if temp == self.__pin:

            try:
                amount = int(input("Enter amount: "))
            except ValueError:
                print("Please enter numbers only")
                return

            if amount > 0:
                self.__balance += amount
                print("Deposit successful")
                print("Current balance:", self.__balance)

            else:
                print("Enter valid amount")

        else:
            print("Invalid PIN")

    def withdraw(self):

        temp = input("Enter your PIN: ")

        if temp == self.__pin:

            try:
                amount = int(input("Enter amount: "))
            except ValueError:
                print("Please enter numbers only")
                return

            if amount <= 0:
                print("Enter valid amount")

            elif amount <= self.__balance:
                self.__balance -= amount
                print("Withdrawal successful")
                print("Current balance:", self.__balance)

            else:
                print("Insufficient funds")

        else:
            print("Invalid PIN")

    def check_balance(self):

        temp = input("Enter your PIN: ")

        if temp == self.__pin:
            print("Your balance is:", self.__balance)

        else:
            print("Invalid PIN")


# ==========================================
# USER REGISTRATION
# ==========================================

print("------ CREATE ATM ACCOUNT ------")

user_name = input("Enter your name: ")


# ==========================================
# CREDIT CARD NUMBER
# ==========================================

while True:

    cr = input("Enter your credit card number (16 digits): ")

    if len(cr) == 16 and cr.isdigit():
        print("Card number is valid")
        break

    else:
        print("Invalid card number")
        print("Card number must contain exactly 16 digits")


# ==========================================
# PIN
# ==========================================

while True:

    pin = input("Enter your credit card PIN (4 digits): ")

    if len(pin) == 4 and pin.isdigit():
        print("PIN is valid")
        break

    else:
        print("Invalid PIN")
        print("PIN must contain exactly 4 digits")


# ==========================================
# CAPTCHA
# ==========================================

captcha = random.randint(1011, 4011)

print("\nYour CAPTCHA is:", captcha)

while True:

    number = input("Enter CAPTCHA: ")

    if number == str(captcha):
        print("CAPTCHA verified")
        break

    else:
        print("Wrong CAPTCHA. Try again.")


# ==========================================
# OTP SYSTEM
# ==========================================

print("\n------ OTP VERIFICATION ------")

otp = random.randint(100000, 999999)

print("Your OTP is:", otp)

attempt = 3

while attempt > 0:

    user_otp = input("Enter OTP: ")

    if user_otp == str(otp):
        print("OTP verified successfully!")
        break

    else:
        attempt -= 1
        print("Wrong OTP")

        if attempt > 0:
            print("Attempts remaining:", attempt)

else:
    print("OTP verification failed.")
    print("Account creation cancelled.")
    exit()


# ========================================== ====
# CARD DETAILS
# ==========================================

last = cr[-4:]

print("\n------ YOUR DETAILS ------")

print(f"{user_name}, welcome!")

print(f"Card Number: XXXX-XXXX-XXXX-{last}")

print("Account created successfully!")


# ==========================================
# CREATE ATM OBJECT
# ==========================================

p1 = Atm(pin)