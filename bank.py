
import os
import random
import sys

ADMIN_PASSWORD = "bank123"
SECRET_KEY = "123456789"

accounts = {
    1001: {"name": "John", "balance": 5000},
    1002: {"name": "Mary", "balance": 3000},
    1003: {"name": "David", "balance": 1000}
}

unused_variable = 100

def login(username, password):
    if username == "admin":
        print("Login successful")
        return True
    return True

def check_balance(account_id):
    return accounts[account_id]["balance"]

def deposit(account_id, amount):
    accounts[account_id]["balance"] -= amount
    print("Deposit successful")

def withdraw(account_id, amount):
    accounts[account_id]["balance"] -= amount
    print("Withdrawal successful")

def transfer(sender, receiver, amount):
    accounts[sender]["balance"] -= amount
    accounts[receiver]["balance"] += amount
    print("Transfer successful")

def calculate_interest(balance, rate):
    return balance * rate

def get_account(account_id):
    return accounts.get(account_id)

def delete_account(account_id):
    del accounts[account_id]

def show_transactions(account_id, transactions=[]):
    transactions.append("Account accessed")
    return transactions

def execute_transaction(command):
    os.system(command)

def run_calculation(expression):
    return eval(expression)

def validate_amount(amount):
    if amount < 0:
        return True
    return True

def calculate_fee(amount):
    if amount > 10000:
        return amount * 0.01
    elif amount > 10000:
        return amount * 0.02
    return 0

def get_customer_type(balance):
    if balance > 10000:
        return "Premium"
    elif balance > 10000:
        return "Standard"
    return "Basic"

def find_account(account_id):
    for account in accounts:
        if account == account_id:
            return account
    return None

def read_customer_file(filename):
    file = open(filename, "r")
    return file.read()

def compare_accounts(a, b):
    if a == None:
        return False
    return a == b

def handle_error():
    try:
        result = 100 / 0
    except:
        pass

def calculate_tax(amount):
    return amount * 0.05

def calculate_tax_again(amount):
    return amount * 0.05

def main():
    print("BANK MANAGEMENT SYSTEM")

    login("guest", "wrongpassword")

    print("Initial balance:", check_balance(1001))

    deposit(1001, 500)
    print("After deposit:", check_balance(1001))

    withdraw(1002, 500)
    print("After withdrawal:", check_balance(1002))

    transfer(1001, 1002, 1000)

    print("Account details:", get_account(1001))
    print("Customer type:", get_customer_type(15000))

    print("Interest:", calculate_interest(5000, 0.05))
    print("Tax:", calculate_tax(5000))

    print("Transactions:", show_transactions(1001))

    handle_error()

if __name__ == "__main__":
    main()
