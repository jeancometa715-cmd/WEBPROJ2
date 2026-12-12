
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILE_NAME = "appointments.json"

BG = "#FFF0F5"
PINK = "#D63384"
DARK = "#70264F"
WHITE = "#FFFFFF"

def load_appointments():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

appointments = load_appointments()
selected_id = None

def save_appointments():
    with open(FILE_NAME, "w") as file:
        json.dump(appointments, file, indent=4)

root = tk.Tk()
root.title("Appointment Booking System")
root.geometry("1050x650")
root.configure(bg=BG)

def clear_form():
    global selected_id
    selected_id = None

    for entry in entries.values():
        entry.delete(0, tk.END)

    save_button.config(text="Book Appointment")

def refresh_table():
    for item in tree.get_children():
        tree.delete(item)

    for appointment in appointments:
        tree.insert("", tk.END, values=(
            appointment["id"],
            appointment["patient"],
            appointment["service"],
            appointment["date"],
            appointment["time"],
            appointment["status"]
        ))

    total_label.config(
        text=f"Total Appointments: {len(appointments)}"
    )

def book_appointment():
    patient = entries["Patient Name"].get().strip()
    service = entries["Service"].get().strip()
    date = entries["Date (YYYY-MM-DD)"].get().strip()
    time = entries["Time (HH:MM)"].get().strip()

    if not all([patient, service, date, time]):
        messagebox.showwarning("Missing Information", "Complete all fields.")
        return

    try:
        appointment_date = datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")

        if appointment_date.date() < datetime.now().date():
            messagebox.showerror("Invalid Date", "Choose today or a future date.")
            return

    except ValueError:
        messagebox.showerror(
            "Invalid Date or Time",
            "Use YYYY-MM-DD for date and HH:MM for time."
        )
        return

    if any(
        a["date"] == date and a["time"] == time
        and a["status"] == "Booked"
        for a in appointments
    ):
        messagebox.showerror(
            "Schedule Unavailable",
            "This time slot is already booked."
        )
        return

    appointment = {
        "id": str(int(datetime.now().timestamp() * 1000)),
        "patient": patient,
        "service": service,
        "date": date,
        "time": time,
        "status": "Booked"
    }

    appointments.append(appointment)
    save_appointments()
    refresh_table()
    clear_form()

    messagebox.showinfo("Success", "Appointment booked successfully!")

def select_appointment(event):
    global selected_id

    selected = tree.selection()

    if not selected:
        return

    values = tree.item(selected[0], "values")
    selected_id = values[0]

    clear_form()
    selected_id = values[0]

    entries["Patient Name"].insert(0, values[1])
    entries["Service"].insert(0, values[2])
    entries["Date (YYYY-MM-DD)"].insert(0, values[3])
    entries["Time (HH:MM)"].insert(0, values[4])

    save_button.config(text="Update Appointment")

def update_appointment():
    global selected_id

    if selected_id is None:
        book_appointment()
        return

    patient = entries["Patient Name"].get().strip()
    service = entries["Service"].get().strip()
    date = entries["Date (YYYY-MM-DD)"].get().strip()
    time = entries["Time (HH:MM)"].get().strip()

    if not all([patient, service, date, time]):
        messagebox.showwarning("Missing Information", "Complete all fields.")
        return

    try:
        appointment_date = datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")

        if appointment_date.date() < datetime.now().date():
            messagebox.showerror("Invalid Date", "Choose today or a future date.")
            return

    except ValueError:
        messagebox.showerror("Invalid Date or Time", "Check your date and time.")
        return

    for appointment in appointments:
        if (
            appointment["date"] == date
            and appointment["time"] == time
            and appointment["status"] == "Booked"
            and appointment["id"] != selected_id
        ):
            messagebox.showerror("Schedule Unavailable", "Time slot is occupied.")
            return

    for appointment in appointments:
        if appointment["id"] == selected_id:
            appointment["patient"] = patient
            appointment["service"] = service
            appointment["date"] = date
            appointment["time"] = time
            break

    save_appointments()
    refresh_table()
    clear_form()

    messagebox.showinfo("Success", "Appointment updated successfully!")

def cancel_appointment():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("No Selection", "Select an appointment first.")
        return

    appointment_id = tree.item(selected[0], "values")[0]

    confirm = messagebox.askyesno(
        "Cancel Appointment",
        "Are you sure you want to cancel this appointment?"
    )

    if confirm:
        for appointment in appointments:
            if appointment["id"] == appointment_id:
                appointment["status"] = "Cancelled"
                break

        save_appointments()
        refresh_table()
        clear_form()

        messagebox.showinfo("Success", "Appointment cancelled.")

def search_appointment():
    query = search_entry.get().strip().lower()

    for item in tree.get_children():
        tree.delete(item)

    for appointment in appointments:
        if (
            query in appointment["patient"].lower()
            or query in appointment["service"].lower()
            or query in appointment["date"].lower()
        ):
            tree.insert("", tk.END, values=(
                appointment["id"],
                appointment["patient"],
                appointment["service"],
                appointment["date"],
                appointment["time"],
                appointment["status"]
            ))

def show_all():
    search_entry.delete(0, tk.END)
    refresh_table()

# Main layout
sidebar = tk.Frame(root, bg=DARK, width=200)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="APPOINTMENTS",
    bg=DARK,
    fg=WHITE,
    font=("Arial", 16, "bold")
).pack(pady=(35, 10))

tk.Label(
    sidebar,
    text="Booking Management",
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
        pady=13,
        font=("Arial", 10),
        cursor="hand2"
    ).pack(fill="x", padx=10, pady=3)

sidebar_button("Dashboard", show_all)
sidebar_button("New Appointment", clear_form)
sidebar_button("View Appointments", show_all)

tk.Label(
    sidebar,
    text="OFFLINE SYSTEM",
    bg=DARK,
    fg="#F8BBD0"
).pack(side="bottom", pady=25)

main = tk.Frame(root, bg=BG)
main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

tk.Label(
    main,
    text="Appointment Booking System",
    bg=BG,
    fg=DARK,
    font=("Arial", 22, "bold")
).pack(anchor="w")

tk.Label(
    main,
    text="Manage patient schedules and appointments",
    bg=BG,
    fg="#8A6075"
).pack(anchor="w", pady=(3, 15))

summary = tk.Frame(main, bg=WHITE, padx=20, pady=15)
summary.pack(fill="x")

total_label = tk.Label(
    summary,
    text=f"Total Appointments: {len(appointments)}",
    bg=WHITE,
    fg=PINK,
    font=("Arial", 15, "bold")
)
total_label.pack(anchor="w")

form = tk.LabelFrame(
    main,
    text=" Appointment Information ",
    bg=WHITE,
    fg=DARK,
    font=("Arial", 11, "bold"),
    padx=12,
    pady=10
)
form.pack(fill="x", pady=12)

entries = {}

fields = [
    "Patient Name",
    "Service",
    "Date (YYYY-MM-DD)",
    "Time (HH:MM)"
]

for index, field in enumerate(fields):
    row = index // 2
    column = (index % 2) * 2

    tk.Label(
        form,
        text=field,
        bg=WHITE,
        fg=DARK,
        font=("Arial", 9, "bold")
    ).grid(row=row * 2, column=column, padx=8, pady=3, sticky="w")

    entry = tk.Entry(form, width=30, font=("Arial", 10))
    entry.grid(row=row * 2 + 1, column=column, padx=8, pady=5)

    entries[field] = entry

button_frame = tk.Frame(form, bg=WHITE)
button_frame.grid(row=4, column=0, columnspan=4, pady=10, sticky="w")

def make_button(text, command, color=PINK):
    return tk.Button(
        button_frame,
        text=text,
        command=command,
        bg=color,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        relief="flat",
        padx=12,
        pady=7,
        font=("Arial", 9, "bold"),
        cursor="hand2"
    )

save_button = make_button("Book Appointment", update_appointment)
save_button.pack(side="left", padx=4)

make_button("Clear", clear_form, "#888888").pack(side="left", padx=4)
make_button("Cancel Selected", cancel_appointment, "#B83265").pack(side="left", padx=4)

search_frame = tk.Frame(main, bg=BG)
search_frame.pack(fill="x", pady=5)

tk.Label(
    search_frame,
    text="Search:",
    bg=BG,
    fg=DARK,
    font=("Arial", 10, "bold")
).pack(side="left")

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=8)

make_button("Search", search_appointment).pack(side="left", padx=3)
make_button("Show All", show_all, "#888888").pack(side="left", padx=3)

table_frame = tk.Frame(main, bg=WHITE)
table_frame.pack(fill="both", expand=True, pady=10)

columns = ("ID", "Patient", "Service", "Date", "Time", "Status")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    tree.heading(column, text=column)
    tree.column(column, width=115, anchor="center")

tree.column("Patient", width=150)
tree.column("ID", width=80)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)

tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

tree.bind("<<TreeviewSelect>>", select_appointment)

refresh_table()

root.mainloop()
