
import json
import os

FILE_NAME = "vehicles.json"

def load_vehicles():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_vehicles():
    with open(FILE_NAME, "w") as file:
        json.dump(vehicles, file, indent=4)

vehicles = load_vehicles()

def add_vehicle():
    print("\n===== ADD VEHICLE =====")

    plate = input("Enter plate number: ").strip().upper()

    if not plate:
        print("Plate number is required.")
        return

    if any(vehicle["plate"] == plate for vehicle in vehicles):
        print("Vehicle with this plate number already exists.")
        return

    brand = input("Enter vehicle brand: ").strip()
    model = input("Enter vehicle model: ").strip()
    year = input("Enter vehicle year: ").strip()
    owner = input("Enter owner's name: ").strip()

    if not all([brand, model, year, owner]):
        print("All fields are required.")
        return

    vehicle = {
        "plate": plate,
        "brand": brand,
        "model": model,
        "year": year,
        "owner": owner
    }

    vehicles.append(vehicle)
    save_vehicles()

    print("Vehicle added successfully!")

def view_vehicles():
    print("\n===== REGISTERED VEHICLES =====")

    if not vehicles:
        print("No vehicle records found.")
        return

    for index, vehicle in enumerate(vehicles, start=1):
        print(f"\nVehicle #{index}")
        print(f"Plate Number: {vehicle['plate']}")
        print(f"Brand: {vehicle['brand']}")
        print(f"Model: {vehicle['model']}")
        print(f"Year: {vehicle['year']}")
        print(f"Owner: {vehicle['owner']}")

def search_vehicle():
    plate = input("\nEnter plate number: ").strip().upper()

    for vehicle in vehicles:
        if vehicle["plate"] == plate:
            print("\n===== VEHICLE FOUND =====")
            print(f"Plate Number: {vehicle['plate']}")
            print(f"Brand: {vehicle['brand']}")
            print(f"Model: {vehicle['model']}")
            print(f"Year: {vehicle['year']}")
            print(f"Owner: {vehicle['owner']}")
            return

    print("Vehicle not found.")

def update_vehicle():
    plate = input("\nEnter plate number to update: ").strip().upper()

    for vehicle in vehicles:
        if vehicle["plate"] == plate:
            print("\nPress Enter to keep the current information.")

            brand = input(f"New brand ({vehicle['brand']}): ").strip()
            model = input(f"New model ({vehicle['model']}): ").strip()
            year = input(f"New year ({vehicle['year']}): ").strip()
            owner = input(f"New owner ({vehicle['owner']}): ").strip()

            if brand:
                vehicle["brand"] = brand
            if model:
                vehicle["model"] = model
            if year:
                vehicle["year"] = year
            if owner:
                vehicle["owner"] = owner

            save_vehicles()
            print("Vehicle updated successfully!")
            return

    print("Vehicle not found.")

def delete_vehicle():
    plate = input("\nEnter plate number to delete: ").strip().upper()

    for index, vehicle in enumerate(vehicles):
        if vehicle["plate"] == plate:
            deleted = vehicles.pop(index)
            save_vehicles()
            print(f"Vehicle {deleted['plate']} deleted successfully!")
            return

    print("Vehicle not found.")

def main():
    while True:
        print("\n===== VEHICLE MANAGEMENT SYSTEM =====")
        print("1. Add Vehicle")
        print("2. View Vehicles")
        print("3. Search Vehicle")
        print("4. Update Vehicle")
        print("5. Delete Vehicle")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_vehicle()
        elif choice == "2":
            view_vehicles()
        elif choice == "3":
            search_vehicle()
        elif choice == "4":
            update_vehicle()
        elif choice == "5":
            delete_vehicle()
        elif choice == "6":
            print("Thank you for using Vehicle Management System!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
