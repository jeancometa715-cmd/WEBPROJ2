
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

expenses = load_expenses()

def add_expense():
    print("\n===== ADD EXPENSE =====")

    name = input("Enter expense name: ").strip()
    category = input("Enter category: ").strip()

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    if not name or not category:
        print("All fields are required.")
        return

    expense = {
        "name": name,
        "category": category,
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")

def view_expenses():
    print("\n===== EXPENSE RECORDS =====")

    if not expenses:
        print("No expenses recorded.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense #{index}")
        print(f"Name: {expense['name']}")
        print(f"Category: {expense['category']}")
        print(f"Amount: ₱{expense['amount']:.2f}")
        print(f"Date: {expense['date']}")

def total_expenses():
    total = sum(expense["amount"] for expense in expenses)

    print("\n===== TOTAL EXPENSES =====")
    print(f"Number of Records: {len(expenses)}")
    print(f"Total Amount: ₱{total:.2f}")

def search_category():
    category = input("\nEnter category to search: ").strip().lower()

    found = False

    for expense in expenses:
        if category in expense["category"].lower():
            print(f"\nName: {expense['name']}")
            print(f"Category: {expense['category']}")
            print(f"Amount: ₱{expense['amount']:.2f}")
            print(f"Date: {expense['date']}")
            found = True

    if not found:
        print("No expenses found in that category.")

def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            deleted = expenses.pop(number - 1)
            save_expenses()
            print(f"{deleted['name']} deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expenses")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            search_category()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
