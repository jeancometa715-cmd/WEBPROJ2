
expenses = []

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))

    expenses.append({
        "name": name,
        "amount": amount
    })

    print("Expense recorded!")

def show_expenses():
    total = 0

    print("\n===== EXPENSE HISTORY =====")

    for expense in expenses:
        print(f"{expense['name']}: ₱{expense['amount']:.2f}")
        total += expense["amount"]

    print("---------------------------")
    print(f"Total Expenses: ₱{total:.2f}")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        break
    else:
        print("Invalid choice.")
