import json
import random
FILE_NAME = "bank_data.json"
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
     json.dump(data, file)
def create_account():
    data = load_data()
    
    name = input("Enter your name: ")
    account_number = str(random.randint(1000, 9999))
    
    data[account_number] = {
        "name": name,
        "balance": 0
    }
    
    save_data(data)
    
    print("Account created successfully!")
    print("Your account number is:", account_number)
def check_balance():
    data = load_data()
    
    account_number = input("Enter account number: ")
    
    if account_number in data:
        print("Account Holder:", data[account_number]["name"])
        print("Balance:", data[account_number]["balance"])
    else:
        print("Account not found!")
while True:
    print("\n1. Create Account")
    print("2. Check Balance")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        check_balance()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
def deposit():
    data = load_data()

    account_number = input("Enter account number: ")

    if account_number in data:
        amount = float(input("Enter amount to deposit: "))
        data[account_number]["balance"] += amount
        save_data(data)
        print("Amount deposited successfully!")
    else:
        print("Account not found!")
while True:
    print("\n1. Create Account")
    print("2. Check Balance")
    print("3. Deposit")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        check_balance()
    elif choice == "3":
        deposit()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
def withdraw():
    data = load_data()

    account_number = input("Enter account number: ")

    if account_number in data:
        amount = float(input("Enter amount to withdraw: "))

        if data[account_number]["balance"] >= amount:
            data[account_number]["balance"] -= amount
            save_data(data)
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance!")
    else:
        print("Account not found!")
while True:
    print("\n1. Create Account")
    print("2. Check Balance")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        check_balance()
    elif choice == "3":
        deposit()
    elif choice == "4":
        withdraw()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")