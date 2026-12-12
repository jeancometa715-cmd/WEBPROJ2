
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILE_NAME = "restaurant_data.json"

BG = "#FFF0F5"
PINK = "#D63384"
DARK = "#70264F"
WHITE = "#FFFFFF"

def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            pass

    return {"menu": [], "orders": []}

data = load_data()
menu_items = data["menu"]
orders = data["orders"]

def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("1100x680")
root.configure(bg=BG)

def refresh_menu():
    for item in menu_tree.get_children():
        menu_tree.delete(item)

    for food in menu_items:
        menu_tree.insert("", tk.END, values=(
            food["id"],
            food["name"],
            food["category"],
            f"₱{food['price']:.2f}"
        ))

    menu_total.config(text=f"Menu Items: {len(menu_items)}")

def refresh_orders():
    for item in order_tree.get_children():
        order_tree.delete(item)

    for order in orders:
        order_tree.insert("", tk.END, values=(
            order["id"],
            order["customer"],
            order["food"],
            order["quantity"],
            f"₱{order['total']:.2f}",
            order["date"]
        ))

    order_total.config(text=f"Total Orders: {len(orders)}")

def add_food():
    name = food_name.get().strip()
    category = food_category.get().strip()
    price = food_price.get().strip()

    if not all([name, category, price]):
        messagebox.showwarning("Missing Information", "Complete all fields.")
        return

    try:
        price = float(price)
        if price <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Price", "Enter a valid price greater than zero.")
        return

    food = {
        "id": str(int(datetime.now().timestamp() * 1000)),
        "name": name,
        "category": category,
        "price": price
    }

    menu_items.append(food)
    save_data()
    refresh_menu()

    food_name.delete(0, tk.END)
    food_category.delete(0, tk.END)
    food_price.delete(0, tk.END)

    update_food_choices()

    messagebox.showinfo("Success", "Food item added successfully!")

def delete_food():
    selected = menu_tree.selection()

    if not selected:
        messagebox.showwarning("No Selection", "Select a food item first.")
        return

    food_id = menu_tree.item(selected[0], "values")[0]

    if messagebox.askyesno("Confirm", "Delete this food item?"):
        menu_items[:] = [food for food in menu_items if food["id"] != food_id]
        save_data()
        refresh_menu()
        update_food_choices()
        messagebox.showinfo("Success", "Food item deleted.")

def update_food_choices():
    food_choice["values"] = [
        food["name"] for food in menu_items
    ]

    if menu_items:
        food_choice.current(0)
    else:
        food_choice.set("")

def place_order():
    customer = customer_name.get().strip()
    food_name_selected = food_choice.get().strip()
    quantity = quantity_entry.get().strip()

    if not customer or not food_name_selected or not quantity:
        messagebox.showwarning("Missing Information", "Complete all order fields.")
        return

    try:
        quantity = int(quantity)
        if quantity <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Quantity", "Enter a valid quantity.")
        return

    food = next(
        (item for item in menu_items if item["name"] == food_name_selected),
        None
    )

    if food is None:
        messagebox.showerror("Error", "Food item not found.")
        return

    total = food["price"] * quantity

    order = {
        "id": str(int(datetime.now().timestamp() * 1000)),
        "customer": customer,
        "food": food["name"],
        "quantity": quantity,
        "total": total,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    orders.append(order)
    save_data()
    refresh_orders()

    customer_name.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Order Successful",
        f"Customer: {customer}\n"
        f"Food: {food['name']}\n"
        f"Quantity: {quantity}\n"
        f"Total Bill: ₱{total:.2f}"
    )

def show_dashboard():
    refresh_menu()
    refresh_orders()

# Sidebar
sidebar = tk.Frame(root, bg=DARK, width=200)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="PINK RESTO",
    bg=DARK,
    fg=WHITE,
    font=("Arial", 19, "bold")
).pack(pady=(35, 5))

tk.Label(
    sidebar,
    text="Restaurant System",
    bg=DARK,
    fg="#F8BBD0"
).pack(pady=(0, 35))

def sidebar_button(text, command):
    tk.Button(
        sidebar,
        text=text,
        command=command,
        bg=DARK,
        fg=WHITE,
        activebackground=PINK,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        padx=20,
        pady=14,
        font=("Arial", 10),
        cursor="hand2"
    ).pack(fill="x", padx=10, pady=3)

sidebar_button("Dashboard", show_dashboard)
sidebar_button("Food Menu", lambda: refresh_menu())
sidebar_button("Order History", lambda: refresh_orders())

tk.Label(
    sidebar,
    text="OFFLINE SYSTEM",
    bg=DARK,
    fg="#F8BBD0"
).pack(side="bottom", pady=25)

# Main area
main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

tk.Label(
    main,
    text="Restaurant Management",
    bg=BG,
    fg=DARK,
    font=("Arial", 23, "bold")
).pack(anchor="w")

tk.Label(
    main,
    text="Manage food menus and customer orders",
    bg=BG,
    fg="#8A6075"
).pack(anchor="w", pady=(3, 12))

# Dashboard cards
cards = tk.Frame(main, bg=BG)
cards.pack(fill="x", pady=5)

menu_card = tk.Frame(cards, bg=WHITE, padx=20, pady=15)
menu_card.pack(side="left", fill="x", expand=True, padx=(0, 8))

menu_total = tk.Label(
    menu_card,
    text=f"Menu Items: {len(menu_items)}",
    bg=WHITE,
    fg=PINK,
    font=("Arial", 15, "bold")
)
menu_total.pack(anchor="w")

order_card = tk.Frame(cards, bg=WHITE, padx=20, pady=15)
order_card.pack(side="left", fill="x", expand=True, padx=(8, 0))

order_total = tk.Label(
    order_card,
    text=f"Total Orders: {len(orders)}",
    bg=WHITE,
    fg=PINK,
    font=("Arial", 15, "bold")
)
order_total.pack(anchor="w")

# Menu form
menu_form = tk.LabelFrame(
    main,
    text=" Add Food Item ",
    bg=WHITE,
    fg=DARK,
    padx=12,
    pady=10
)
menu_form.pack(fill="x", pady=10)

food_name = tk.Entry(menu_form, width=22)
food_category = tk.Entry(menu_form, width=22)
food_price = tk.Entry(menu_form, width=15)

for index, (label, entry) in enumerate([
    ("Food Name", food_name),
    ("Category", food_category),
    ("Price (₱)", food_price)
]):
    tk.Label(
        menu_form,
        text=label,
        bg=WHITE,
        fg=DARK
    ).grid(row=0, column=index, padx=8, sticky="w")

    entry.grid(row=1, column=index, padx=8, pady=5)

def make_button(parent, text, command, color=PINK):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        relief="flat",
        padx=12,
        pady=7,
        font=("Arial", 9, "bold"),
        cursor="hand2"
    )

make_button(menu_form, "Add Food", add_food).grid(
    row=1, column=3, padx=8
)

# Menu table
tk.Label(
    main,
    text="Food Menu",
    bg=BG,
    fg=DARK,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(8, 3))

menu_tree = ttk.Treeview(
    main,
    columns=("ID", "Name", "Category", "Price"),
    show="headings",
    height=5
)

for col in ("ID", "Name", "Category", "Price"):
    menu_tree.heading(col, text=col)
    menu_tree.column(col, width=150, anchor="center")

menu_tree.column("ID", width=90)
menu_tree.pack(fill="x")

make_button(main, "Delete Selected Food", delete_food, "#B83265").pack(
    anchor="e", pady=5
)

# Order form
order_form = tk.LabelFrame(
    main,
    text=" Place Customer Order ",
    bg=WHITE,
    fg=DARK,
    padx=12,
    pady=10
)
order_form.pack(fill="x", pady=8)

tk.Label(
    order_form,
    text="Customer Name",
    bg=WHITE,
    fg=DARK
).grid(row=0, column=0, padx=8, sticky="w")

customer_name = tk.Entry(order_form, width=22)
customer_name.grid(row=1, column=0, padx=8, pady=5)

tk.Label(
    order_form,
    text="Select Food",
    bg=WHITE,
    fg=DARK
).grid(row=0, column=1, padx=8, sticky="w")

food_choice = ttk.Combobox(
    order_form,
    width=20,
    state="readonly"
)
food_choice.grid(row=1, column=1, padx=8, pady=5)

tk.Label(
    order_form,
    text="Quantity",
    bg=WHITE,
    fg=DARK
).grid(row=0, column=2, padx=8, sticky="w")

quantity_entry = tk.Entry(order_form, width=12)
quantity_entry.grid(row=1, column=2, padx=8, pady=5)

make_button(order_form, "Place Order", place_order).grid(
    row=1, column=3, padx=10
)

# Order history
tk.Label(
    main,
    text="Recent Orders",
    bg=BG,
    fg=DARK,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(8, 3))

order_tree = ttk.Treeview(
    main,
    columns=("ID", "Customer", "Food", "Quantity", "Total", "Date"),
    show="headings",
    height=5
)

for col in ("ID", "Customer", "Food", "Quantity", "Total", "Date"):
    order_tree.heading(col, text=col)
    order_tree.column(col, width=110, anchor="center")

order_tree.column("ID", width=70)
order_tree.pack(fill="both", expand=True)

update_food_choices()
refresh_menu()
refresh_orders()

root.mainloop()
