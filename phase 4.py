import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

STUDENT_FILE = "students.csv"


# =========================
# CREATE CSV FILE
# =========================

def create_student_file():
    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Student ID",
                "Name",
                "Department",
                "Attendance %"
            ])


# =========================
# ADD STUDENT
# =========================

def add_student():
    sid = entry_id.get()
    name = entry_name.get()
    dept = entry_dept.get()
    attendance = entry_attendance.get()

    if sid == "" or name == "":
        messagebox.showerror(
            "Error",
            "Student ID and Name are required"
        )
        return

    with open(STUDENT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            sid,
            name,
            dept,
            attendance
        ])

    messagebox.showinfo(
        "Success",
        "Student Added Successfully"
    )

    clear_entries()
    load_students()


# =========================
# CLEAR INPUT FIELDS
# =========================

def clear_entries():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_dept.delete(0, tk.END)
    entry_attendance.delete(0, tk.END)


# =========================
# LOAD STUDENTS
# =========================

def load_students():

    for item in tree.get_children():
        tree.delete(item)

    if not os.path.exists(STUDENT_FILE):
        return

    with open(STUDENT_FILE, "r") as file:
        reader = csv.reader(file)

        next(reader, None)

        for row in reader:
            tree.insert("", tk.END, values=row)


# =========================
# SEARCH STUDENT
# =========================

def search_student():

    keyword = search_entry.get().lower()

    for item in tree.get_children():
        tree.delete(item)

    if not os.path.exists(STUDENT_FILE):
        return

    with open(STUDENT_FILE, "r") as file:
        reader = csv.reader(file)

        next(reader, None)

        for row in reader:

            if keyword in row[1].lower():
                tree.insert(
                    "",
                    tk.END,
                    values=row
                )


# =========================
# ELIGIBILITY CHECKER
# =========================

def eligibility_status():

    try:
        attendance = float(
            entry_attendance.get()
        )

        if attendance >= 75:
            messagebox.showinfo(
                "Eligibility",
                "Eligible for Exam"
            )

        else:
            messagebox.showwarning(
                "Eligibility",
                "Not Eligible for Exam"
            )

    except:
        messagebox.showerror(
            "Error",
            "Enter a valid attendance percentage"
        )


# =========================
# RISK ANALYSIS
# =========================

def risk_status():

    try:

        attendance = float(
            entry_attendance.get()
        )

        if attendance > 85:
            risk = "SAFE"

        elif attendance >= 75:
            risk = "MODERATE"

        else:
            risk = "HIGH RISK"

        messagebox.showinfo(
            "Risk Classification",
            risk
        )

    except:
        messagebox.showerror(
            "Error",
            "Invalid attendance value"
        )


# =========================
# GUI SETUP
# =========================

create_student_file()

root = tk.Tk()

root.title(
    "KTU Attendance Predictor Dashboard"
)

root.geometry("1000x650")

root.resizable(True, True)


# =========================
# TITLE
# =========================

title = tk.Label(
    root,
    text="KTU Attendance Predictor & Eligibility Dashboard",
    font=("Arial", 18, "bold")
)

title.pack(pady=10)


# =========================
# INPUT FRAME
# =========================

input_frame = tk.Frame(root)

input_frame.pack(pady=10)

tk.Label(
    input_frame,
    text="Student ID"
).grid(row=0, column=0, padx=5, pady=5)

entry_id = tk.Entry(input_frame, width=30)

entry_id.grid(row=0, column=1)

tk.Label(
    input_frame,
    text="Student Name"
).grid(row=1, column=0, padx=5, pady=5)

entry_name = tk.Entry(input_frame, width=30)

entry_name.grid(row=1, column=1)

tk.Label(
    input_frame,
    text="Department"
).grid(row=2, column=0, padx=5, pady=5)

entry_dept = tk.Entry(input_frame, width=30)

entry_dept.grid(row=2, column=1)

tk.Label(
    input_frame,
    text="Attendance %"
).grid(row=3, column=0, padx=5, pady=5)

entry_attendance = tk.Entry(input_frame, width=30)

entry_attendance.grid(row=3, column=1)


# =========================
# BUTTONS
# =========================

button_frame = tk.Frame(root)

button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Student",
    width=18,
    command=add_student
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Check Eligibility",
    width=18,
    command=eligibility_status
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Risk Status",
    width=18,
    command=risk_status
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Refresh",
    width=18,
    command=load_students
).grid(row=0, column=3, padx=5)


# =========================
# SEARCH BAR
# =========================

search_frame = tk.Frame(root)

search_frame.pack(pady=10)

tk.Label(
    search_frame,
    text="Search Student"
).grid(row=0, column=0)

search_entry = tk.Entry(
    search_frame,
    width=30
)

search_entry.grid(
    row=0,
    column=1,
    padx=5
)

tk.Button(
    search_frame,
    text="Search",
    command=search_student
).grid(row=0, column=2)


# =========================
# STUDENT TABLE
# =========================

tree = ttk.Treeview(
    root,
    columns=(
        "ID",
        "Name",
        "Department",
        "Attendance"
    ),
    show="headings"
)

tree.heading(
    "ID",
    text="Student ID"
)

tree.heading(
    "Name",
    text="Name"
)

tree.heading(
    "Department",
    text="Department"
)

tree.heading(
    "Attendance",
    text="Attendance %"
)

tree.column("ID", width=150)
tree.column("Name", width=250)
tree.column("Department", width=200)
tree.column("Attendance", width=150)

tree.pack(
    fill=tk.BOTH,
    expand=True,
    padx=10,
    pady=10
)


# =========================
# INITIAL LOAD
# =========================

load_students()

root.mainloop()
