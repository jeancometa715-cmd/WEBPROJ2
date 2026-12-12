
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "medical_records.json"

BG = "#FFF0F5"
PINK = "#D63384"
DARK = "#70264F"
WHITE = "#FFFFFF"
LIGHT = "#FCE4EC"

def load_records():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

records = load_records()

def save_records():
    with open(FILE_NAME, "w") as file:
        json.dump(records, file, indent=4)

root = tk.Tk()
root.title("Medical Records Management System")
root.geometry("1100x650")
root.configure(bg=BG)
root.minsize(900, 550)

selected_id = None

def clear_form():
    global selected_id
    selected_id = None

    for entry in entries.values():
        entry.delete(0, tk.END)

    id_entry.config(state="normal")
    save_button.config(text="Add Patient")

def refresh_table():
    for item in tree.get_children():
        tree.delete(item)

    for patient in records:
        tree.insert("", tk.END, values=(
            patient["id"],
            patient["name"],
            patient["age"],
            patient["gender"],
            patient["diagnosis"],
            patient["treatment"]
        ))

    total_label.config(text=f"Total Patients: {len(records)}")

def add_patient():
    patient_id = entries["Patient ID"].get().strip()
    name = entries["Name"].get().strip()
    age = entries["Age"].get().strip()
    gender = entries["Gender"].get().strip()
    diagnosis = entries["Diagnosis"].get().strip()
    treatment = entries["Treatment"].get().strip()

    if not all([patient_id, name, age, gender, diagnosis, treatment]):
        messagebox.showwarning("Missing Information", "Please complete all fields.")
        return

    if not age.isdigit() or int(age) < 0:
        messagebox.showerror("Invalid Age", "Please enter a valid age.")
        return

    if any(p["id"] == patient_id for p in records):
        messagebox.showerror("Duplicate ID", "Patient ID already exists.")
        return

    records.append({
        "id": patient_id,
        "name": name,
        "age": int(age),
        "gender": gender,
        "diagnosis": diagnosis,
        "treatment": treatment
    })

    save_records()
    refresh_table()
    clear_form()

    messagebox.showinfo("Success", "Patient added successfully!")

def select_patient(event):
    global selected_id

    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0], "values")
    selected_id = values[0]

    clear_form()
    selected_id = values[0]

    id_entry.config(state="normal")
    entries["Patient ID"].insert(0, values[0])
    id_entry.config(state="disabled")

    entries["Name"].insert(0, values[1])
    entries["Age"].insert(0, values[2])
    entries["Gender"].insert(0, values[3])
    entries["Diagnosis"].insert(0, values[4])
    entries["Treatment"].insert(0, values[5])

    save_button.config(text="Update Patient")

def update_patient():
    global selected_id

    if selected_id is None:
        add_patient()
        return

    name = entries["Name"].get().strip()
    age = entries["Age"].get().strip()
    gender = entries["Gender"].get().strip()
    diagnosis = entries["Diagnosis"].get().strip()
    treatment = entries["Treatment"].get().strip()

    if not all([name, age, gender, diagnosis, treatment]):
        messagebox.showwarning("Missing Information", "Please complete all fields.")
        return

    if not age.isdigit() or int(age) < 0:
        messagebox.showerror("Invalid Age", "Please enter a valid age.")
        return

    for patient in records:
        if patient["id"] == selected_id:
            patient["name"] = name
            patient["age"] = int(age)
            patient["gender"] = gender
            patient["diagnosis"] = diagnosis
            patient["treatment"] = treatment
            break

    save_records()
    refresh_table()
    clear_form()

    messagebox.showinfo("Success", "Patient updated successfully!")

def delete_patient():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("No Selection", "Please select a patient.")
        return

    patient_id = tree.item(selected[0], "values")[0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this patient record?"
    )

    if confirm:
        records[:] = [p for p in records if p["id"] != patient_id]

        save_records()
        refresh_table()
        clear_form()

        messagebox.showinfo("Success", "Patient deleted successfully!")

def search_patient():
    query = search_entry.get().strip().lower()

    for item in tree.get_children():
        tree.delete(item)

    for patient in records:
        if (
            query in patient["id"].lower()
            or query in patient["name"].lower()
        ):
            tree.insert("", tk.END, values=(
                patient["id"],
                patient["name"],
                patient["age"],
                patient["gender"],
                patient["diagnosis"],
                patient["treatment"]
            ))

def show_all():
    search_entry.delete(0, tk.END)
    refresh_table()

def show_dashboard():
    refresh_table()
    clear_form()
    search_entry.delete(0, tk.END)

# Sidebar
sidebar = tk.Frame(root, bg=DARK, width=210)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="MEDICAL CARE",
    bg=DARK,
    fg=WHITE,
    font=("Arial", 17, "bold")
).pack(pady=(35, 5))

tk.Label(
    sidebar,
    text="Patient Management",
    bg=DARK,
    fg="#F8BBD0",
    font=("Arial", 9)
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
        font=("Arial", 11),
        relief="flat",
        anchor="w",
        padx=25,
        pady=13,
        cursor="hand2"
    ).pack(fill="x", padx=10, pady=3)

sidebar_button("Dashboard", show_dashboard)
sidebar_button("Patient Records", show_all)
sidebar_button("Clear Form", clear_form)

tk.Label(
    sidebar,
    text="OFFLINE SYSTEM",
    bg=DARK,
    fg="#F8BBD0",
    font=("Arial", 9, "bold")
).pack(side="bottom", pady=25)

# Main content
main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

tk.Label(
    main,
    text="Medical Records Dashboard",
    bg=BG,
    fg=DARK,
    font=("Arial", 22, "bold")
).pack(anchor="w")

tk.Label(
    main,
    text="Manage and organize patient information",
    bg=BG,
    fg="#8A6075",
    font=("Arial", 10)
).pack(anchor="w", pady=(3, 15))

# Total patients
summary = tk.Frame(main, bg=WHITE, padx=20, pady=15)
summary.pack(fill="x", pady=5)

total_label = tk.Label(
    summary,
    text=f"Total Patients: {len(records)}",
    bg=WHITE,
    fg=PINK,
    font=("Arial", 16, "bold")
)
total_label.pack(anchor="w")

# Form
form = tk.LabelFrame(
    main,
    text=" Patient Information ",
    bg=WHITE,
    fg=DARK,
    font=("Arial", 11, "bold"),
    padx=15,
    pady=12
)
form.pack(fill="x", pady=12)

entries = {}

fields = [
    "Patient ID",
    "Name",
    "Age",
    "Gender",
    "Diagnosis",
    "Treatment"
]

for index, field in enumerate(fields):
    row = index // 3
    column = (index % 3) * 2

    tk.Label(
        form,
        text=field,
        bg=WHITE,
        fg=DARK,
        font=("Arial", 9, "bold")
    ).grid(row=row * 2, column=column, sticky="w", padx=8, pady=3)

    if field == "Gender":
        entry = ttk.Combobox(
            form,
            values=["Male", "Female", "Other"],
            state="readonly",
            width=22
        )
    else:
        entry = tk.Entry(form, width=25, font=("Arial", 10))

    entry.grid(row=row * 2 + 1, column=column, padx=8, pady=5, sticky="ew")
    entries[field] = entry

id_entry = entries["Patient ID"]

# Buttons
button_frame = tk.Frame(form, bg=WHITE)
button_frame.grid(row=4, column=0, columnspan=6, sticky="w", pady=12)

def make_button(text, command, color=PINK):
    return tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        font=("Arial", 9, "bold"),
        relief="flat",
        padx=15,
        pady=8,
        cursor="hand2"
    )

save_button = make_button("Add Patient", update_patient)
save_button.pack(side="left", padx=4)

make_button("Clear", clear_form, "#888888").pack(side="left", padx=4)
make_button("Delete Selected", delete_patient, "#B83265").pack(side="left", padx=4)

# Search
search_frame = tk.Frame(main, bg=BG)
search_frame.pack(fill="x", pady=5)

tk.Label(
    search_frame,
    text="Search Patient:",
    bg=BG,
    fg=DARK,
    font=("Arial", 10, "bold")
).pack(side="left", padx=(0, 8))

search_entry = tk.Entry(search_frame, font=("Arial", 10), width=30)
search_entry.pack(side="left", padx=5)

make_button("Search", search_patient).pack(side="left", padx=4)
make_button("Show All", show_all, "#888888").pack(side="left", padx=4)

# Patient table
table_frame = tk.Frame(main, bg=WHITE)
table_frame.pack(fill="both", expand=True, pady=10)

columns = (
    "ID",
    "Name",
    "Age",
    "Gender",
    "Diagnosis",
    "Treatment"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    tree.heading(column, text=column)
    tree.column(column, width=115, anchor="center")

tree.column("Name", width=150)
tree.column("Diagnosis", width=150)
tree.column("Treatment", width=150)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

tree.bind("<<TreeviewSelect>>", select_patient)

refresh_table()

root.mainloop()
