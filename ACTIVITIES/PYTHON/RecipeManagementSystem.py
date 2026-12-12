
import json
import os

FILE_NAME = "recipes.json"

def load_recipes():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

def save_recipes():
    with open(FILE_NAME, "w") as file:
        json.dump(recipes, file, indent=4)

recipes = load_recipes()

def add_recipe():
    print("\n===== ADD RECIPE =====")

    name = input("Enter recipe name: ").strip()
    ingredients = input("Enter ingredients: ").strip()
    instructions = input("Enter cooking instructions: ").strip()

    if not name or not ingredients or not instructions:
        print("All fields are required.")
        return

    recipe = {
        "name": name,
        "ingredients": ingredients,
        "instructions": instructions
    }

    recipes.append(recipe)
    save_recipes()

    print("Recipe added successfully!")

def view_recipes():
    print("\n===== ALL RECIPES =====")

    if not recipes:
        print("No recipes available.")
        return

    for index, recipe in enumerate(recipes, start=1):
        print(f"\nRecipe #{index}")
        print(f"Name: {recipe['name']}")
        print(f"Ingredients: {recipe['ingredients']}")
        print(f"Instructions: {recipe['instructions']}")

def search_recipe():
    print("\n===== SEARCH RECIPE =====")

    search = input("Enter recipe name: ").strip().lower()

    found = False

    for recipe in recipes:
        if search in recipe["name"].lower():
            print(f"\nName: {recipe['name']}")
            print(f"Ingredients: {recipe['ingredients']}")
            print(f"Instructions: {recipe['instructions']}")
            found = True

    if not found:
        print("Recipe not found.")

def delete_recipe():
    view_recipes()

    if not recipes:
        return

    try:
        number = int(input("\nEnter recipe number to delete: "))

        if 1 <= number <= len(recipes):
            deleted = recipes.pop(number - 1)
            save_recipes()
            print(f"{deleted['name']} deleted successfully!")
        else:
            print("Invalid recipe number.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    while True:
        print("\n===== RECIPE MANAGEMENT SYSTEM =====")
        print("1. Add Recipe")
        print("2. View Recipes")
        print("3. Search Recipe")
        print("4. Delete Recipe")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_recipe()
        elif choice == "2":
            view_recipes()
        elif choice == "3":
            search_recipe()
        elif choice == "4":
            delete_recipe()
        elif choice == "5":
            print("Thank you for using Recipe Management System!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
