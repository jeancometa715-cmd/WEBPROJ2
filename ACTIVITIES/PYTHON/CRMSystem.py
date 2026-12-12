
import json
import os

FILE_NAME = "customers.json"

def load_customers():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_customers():
    with open(FILE_NAME, "w") as file:
        json.dump(customers, file, indent=4)

customers = load_customers()

def add_customer():
    print("\n===== ADD CUSTOMER =====")

    name = input("Enter customer name: ").strip()
    email = input("Enter email address: ").strip()
    phone = input("Enter phone number: ").strip()
    address = input("Enter address: ").strip()

    if not name or not email or not phone or not address:
        print("All fields are required.")
        return

    customer = {
        "name": name,
        "email": email,
        "phone": phone,
        "address": address
    }

    customers.append(customer)
    save_customers()

    print("Customer added successfully!")

def view_customers():
    print("\n===== CUSTOMER RECORDS =====")

    if not customers:
        print("No customer records found.")
        return

    for index, customer in enumerate(customers, start=1):
        print(f"\nCustomer #{index}")
        print(f"Name: {customer['name']}")
        print(f"Email: {customer['email']}")
        print(f"Phone: {customer['phone']}")
        print(f"Address: {customer['address']}")

def search_customer():
    search = input("\nEnter customer name: ").strip().lower()

    found = False

    for customer in customers:
        if search in customer["name"].lower():
            print("\nCustomer Found!")
            print(f"Name: {customer['name']}")
            print(f"Email: {customer['email']}")
            print(f"Phone: {customer['phone']}")
            print(f"Address: {customer['address']}")
            found = True

    if not found:
        print("Customer not found.")

def update_customer():
    view_customers()

    if not customers:
        return

    try:
        number = int(input("\nEnter customer number to update: "))

        if not 1 <= number <= len(customers):
            print("Invalid customer number.")
            return

        customer = customers[number - 1]

        print("\nPress Enter to keep the current information.")

        name = input(f"New name ({customer['name']}): ").strip()
        email = input(f"New email ({customer['email']}): ").strip()
        phone = input(f"New phone ({customer['phone']}): ").strip()
        address = input(f"New address ({customer['address']}): ").strip()

        if name:
            customer["name"] = name
        if email:
            customer["email"] = email
        if phone:
            customer["phone"] = phone
        if address:
            customer["address"] = address

        save_customers()
        print("Customer information updated successfully!")

    except ValueError:
        print("Please enter a valid number.")

def delete_customer():
    view_customers()

    if not customers:
        return

    try:
        number = int(input("\nEnter customer number to delete: "))

        if 1 <= number <= len(customers):
            deleted = customers.pop(number - 1)
            save_customers()
            print(f"{deleted['name']} deleted successfully!")
        else:
            print("Invalid customer number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== CRM SYSTEM =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_customers()
        elif choice == "3":
            search_customer()
        elif choice == "4":
            update_customer()
        elif choice == "5":
            delete_customer()
        elif choice == "6":
            print("Thank you for using CRM System!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
