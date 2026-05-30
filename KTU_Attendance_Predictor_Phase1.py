
# KTU Attendance Predictor - Phase 1 MVP
# Run in Python IDLE

import csv
import os

STUDENTS_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"
LEAVES_FILE = "leaves.csv"

def initialize_files():
    files = {
        STUDENTS_FILE: ["student_id", "name"],
        ATTENDANCE_FILE: ["student_id", "subject", "total_classes", "attended_classes"],
        LEAVES_FILE: ["student_id", "leave_type", "approved_classes"]
    }
    for file, header in files.items():
        if not os.path.exists(file):
            with open(file, "w", newline="") as f:
                csv.writer(f).writerow(header)

def add_student():
    sid = input("Student ID: ")
    name = input("Name: ")
    with open(STUDENTS_FILE, "a", newline="") as f:
        csv.writer(f).writerow([sid, name])
    print("Student added.")

def mark_attendance():
    sid = input("Student ID: ")
    subject = input("Subject: ")
    total = int(input("Total classes conducted: "))
    attended = int(input("Classes attended: "))
    with open(ATTENDANCE_FILE, "a", newline="") as f:
        csv.writer(f).writerow([sid, subject, total, attended])
    print("Attendance recorded.")

def add_leave():
    sid = input("Student ID: ")
    leave_type = input("Leave Type (Duty/Medical/Sports/NSS/NCC/etc): ")
    approved = int(input("Approved attendance-credit classes: "))
    with open(LEAVES_FILE, "a", newline="") as f:
        csv.writer(f).writerow([sid, leave_type, approved])
    print("Leave recorded.")

def attendance_summary():
    sid = input("Student ID: ")

    total_classes = 0
    attended = 0
    leave_credits = 0

    with open(ATTENDANCE_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["student_id"] == sid:
                total_classes += int(row["total_classes"])
                attended += int(row["attended_classes"])

    with open(LEAVES_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["student_id"] == sid:
                leave_credits += int(row["approved_classes"])

    if total_classes == 0:
        print("No attendance records found.")
        return

    effective_attendance = attended + leave_credits
    percentage = (effective_attendance / total_classes) * 100

    status = "Eligible" if percentage >= 75 else "Not Eligible"

    print("\n===== ATTENDANCE REPORT =====")
    print("Actual Attendance:", attended)
    print("Attendance Credits:", leave_credits)
    print("Effective Attendance:", effective_attendance)
    print("Total Classes:", total_classes)
    print("Attendance %:", round(percentage, 2))
    print("Status:", status)

def recovery_calculator():
    sid = input("Student ID: ")

    total_classes = 0
    attended = 0
    leave_credits = 0

    with open(ATTENDANCE_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["student_id"] == sid:
                total_classes += int(row["total_classes"])
                attended += int(row["attended_classes"])

    with open(LEAVES_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["student_id"] == sid:
                leave_credits += int(row["approved_classes"])

    effective = attended + leave_credits

    needed = 0
    while ((effective + needed) / (total_classes + needed)) * 100 < 75:
        needed += 1

    print("Classes needed to reach 75%:", needed)

def menu():
    initialize_files()

    while True:
        print("\nKTU Attendance Predictor - Phase 1")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. Add Leave")
        print("4. Attendance Summary")
        print("5. Recovery Calculator")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            add_leave()
        elif choice == "4":
            attendance_summary()
        elif choice == "5":
            recovery_calculator()
        elif choice == "6":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()
