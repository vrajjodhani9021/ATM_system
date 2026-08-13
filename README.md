# ATM Management System

A simple **ATM Management System** built using Python and Object-Oriented Programming (OOP).

This project demonstrates ATM operations such as PIN verification, deposit, withdrawal, balance checking, PIN changing with OTP verification, CAPTCHA verification, and mobile number verification.

## Features

* User registration
* 10-digit mobile number validation
* 16-digit credit card number validation
* 4-digit PIN validation
* CAPTCHA verification
* 6-digit OTP verification
* Mobile number verification
* Deposit money
* Withdraw money
* Check account balance
* Change PIN
* OTP verification while changing PIN
* Confirm new PIN
* Credit card number masking
* Mobile number masking
* Private data using Python encapsulation

## Technologies Used

* Python 3
* `random` module
* Object-Oriented Programming (OOP)
* Classes and Objects
* Encapsulation
* Loops
* Conditional Statements
* Exception Handling
* Input Validation

## Project Structure

```text
ATM-Management-System/
│
├── main.py
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
```

### 2. Open the project

```bash
cd ATM-Management-System
```

### 3. Run the Python program

```bash
python main.py
```

Or on Windows:

```bash
py main.py
```

## Registration Process

When the program starts, the user needs to enter:

### 1. User Name

```text
Enter your name: Vraj
```

### 2. Mobile Number

The program accepts exactly 10 digits.

```text
Enter your mobile number (10 digits): 9876543210
```

### 3. Credit Card Number

The program accepts exactly 16 digits.

```text
Enter your credit card number (16 digits): 1234567890123456
```

The card number is displayed in masked format:

```text
Card Number: XXXX-XXXX-XXXX-3456
```

### 4. PIN

The PIN must contain exactly 4 digits.

```text
Enter your credit card PIN (4 digits): 1234
```

### 5. CAPTCHA Verification

A random CAPTCHA is generated.

```text
Your CAPTCHA is: 2567
Enter CAPTCHA: 2567
CAPTCHA verified
```

### 6. OTP Verification

A random 6-digit OTP is generated for account verification.

```text
------ ACCOUNT OTP VERIFICATION ------

OTP sent to: 9876543210
Your OTP is: 583214

Enter OTP: 583214
OTP verified successfully!
```

> **Note:** The OTP is printed on the console only for this learning/demo project. A real banking application would send the OTP through an SMS/OTP service.

## ATM Menu

After successful registration and verification, the ATM menu appears:

```text
==========================
     ATM MENU
==========================

1. Deposit
2. Withdraw
3. Check Balance
4. Change PIN
5. Exit
```

## 1. Deposit

The user enters the PIN and amount.

```text
Enter your PIN: 1234
Enter amount: 5000

Deposit successful
Current balance: 5000
```

## 2. Withdraw

The user enters the PIN and withdrawal amount.

```text
Enter your PIN: 1234
Enter amount: 1000

Withdrawal successful
Current balance: 4000
```

The program also checks whether sufficient balance is available.

```text
Insufficient funds
```

## 3. Check Balance

The user enters the PIN to check the current balance.

```text
Enter your PIN: 1234
Your balance is: 4000
```

## 4. Change PIN

Changing the PIN requires multiple security steps:

```text
Old PIN
   ↓
OTP Verification
   ↓
New PIN
   ↓
Confirm New PIN
   ↓
PIN Changed
```

Example:

```text
------ CHANGE PIN ------

Enter old PIN: 1234
Old PIN verified

------ MOBILE OTP VERIFICATION ------

OTP sent to: 9876543210
Your OTP is: 583214

Enter OTP: 583214
OTP verified successfully!

Enter new PIN: 5678
Confirm new PIN: 5678

PIN changed successfully!
```

The user gets **3 OTP attempts**.

## 5. Exit

Selecting option `5` exits the ATM.

```text
Thank you! Goodbye.
```

## OOP Concepts Used

### Class

The project uses an `Atm` class:

```python
class Atm:
```

### Constructor

The `__init__()` method initializes PIN, mobile number, and balance:

```python
def __init__(self, pin, mobile_number):
    self.__pin = pin
    self.__mobile_number = mobile_number
    self.__balance = 0
```

### Encapsulation

PIN, mobile number, and balance are stored using private variables:

```python
self.__pin
self.__mobile_number
self.__balance
```

The double underscore `__` provides name mangling and helps prevent direct access from outside the class.

### Methods

The project contains methods such as:

```python
deposit()
withdraw()
check_balance()
change_pin()
verify_otp()
set_pin()
get_pin()
```

## Security Features in This Learning Project

* PIN validation
* Old PIN verification
* OTP verification
* CAPTCHA verification
* OTP attempt limit
* Card number masking
* Mobile number masking
* Input validation

## Future Improvements

The project can be extended with:

* Multiple user accounts
* Database integration using MySQL or MongoDB
* Transaction history
* Account number generation
* Login system
* Email/SMS OTP API
* Password/PIN hashing
* Admin panel
* Transfer money between accounts
* Mini statement
* Daily withdrawal limits
* GUI using Tkinter
* Web version using Flask/FastAPI

## Disclaimer

This project is created for **learning and educational purposes only**.

It is not a real banking application and should not be used to process real financial transactions or sensitive banking information.

## Author

**Vraj**

---

⭐ If you found this project useful, consider giving the repository a star on GitHub.
