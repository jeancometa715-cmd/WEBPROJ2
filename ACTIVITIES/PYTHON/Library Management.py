
books = []

def add_book():
    title = input("Enter book title: ")
    books.append({
        "title": title,
        "borrowed": False
    })
    print("Book added!")

def view_books():
    print("\n===== LIBRARY BOOKS =====")

    for index, book in enumerate(books, start=1):
        status = "Borrowed" if book["borrowed"] else "Available"
        print(f"{index}. {book['title']} - {status}")

def borrow_book():
    view_books()
    number = int(input("Book number: ")) - 1

    if 0 <= number < len(books):
        if not books[number]["borrowed"]:
            books[number]["borrowed"] = True
            print("Book borrowed!")
        else:
            print("Book is already borrowed.")
    else:
        print("Book not found.")

def return_book():
    view_books()
    number = int(input("Book number: ")) - 1

    if 0 <= number < len(books):
        books[number]["borrowed"] = False
        print("Book returned!")
    else:
        print("Book not found.")

while True:
    print("\n1. Add Book")
    print("2. View Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        borrow_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
