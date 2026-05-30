
# KTU Attendance Predictor - Phase 2
# Adds analytics, graphs, reports and risk scoring

import csv
import os
import matplotlib.pyplot as plt

STUDENTS_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"
LEAVES_FILE = "leaves.csv"

def attendance_data(student_id):
    total = 0
    attended = 0
    credits = 0

    if os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, newline="") as f:
            for row in csv.DictReader(f):
                if row["student_id"] == student_id:
                    total += int(row["total_classes"])
                    attended += int(row["attended_classes"])

    if os.path.exists(LEAVES_FILE):
        with open(LEAVES_FILE, newline="") as f:
            for row in csv.DictReader(f):
                if row["student_id"] == student_id:
                    credits += int(row["approved_classes"])

    effective = attended + credits
    percentage = (effective / total * 100) if total else 0
    return total, attended, credits, effective, percentage

def risk_level(p):
    if p >= 85:
        return "SAFE"
    elif p >= 75:
        return "MODERATE"
    return "HIGH RISK"

def student_report():
    sid = input("Student ID: ")
    total, attended, credits, effective, percentage = attendance_data(sid)

    print("\n===== REPORT =====")
    print("Total Classes:", total)
    print("Attended:", attended)
    print("Leave Credits:", credits)
    print("Effective Attendance:", effective)
    print("Percentage:", round(percentage,2))
    print("Eligibility:", "Eligible" if percentage >= 75 else "Not Eligible")
    print("Risk Level:", risk_level(percentage))

def subject_wise_report():
    sid = input("Student ID: ")
    print("\n===== SUBJECT REPORT =====")

    with open(ATTENDANCE_FILE, newline="") as f:
        for row in csv.DictReader(f):
            if row["student_id"] == sid:
                total = int(row["total_classes"])
                attended = int(row["attended_classes"])
                percent = (attended/total)*100 if total else 0
                print(f"{row['subject']} : {percent:.2f}%")

def attendance_graph():
    sid = input("Student ID: ")

    subjects = []
    percentages = []

    with open(ATTENDANCE_FILE, newline="") as f:
        for row in csv.DictReader(f):
            if row["student_id"] == sid:
                total = int(row["total_classes"])
                attended = int(row["attended_classes"])

                subjects.append(row["subject"])
                percentages.append((attended/total)*100 if total else 0)

    if not subjects:
        print("No data found.")
        return

    plt.figure(figsize=(8,4))
    plt.bar(subjects, percentages)
    plt.title("Subject-wise Attendance")
    plt.ylabel("Attendance %")
    plt.tight_layout()
    plt.show()

def shortage_report():
    print("\n===== SHORTAGE REPORT =====")

    if not os.path.exists(STUDENTS_FILE):
        return

    with open(STUDENTS_FILE, newline="") as f:
        for student in csv.DictReader(f):
            sid = student["student_id"]
            total, attended, credits, effective, percentage = attendance_data(sid)

            if percentage < 75:
                print(student["name"], "-", round(percentage,2), "%")

def recovery_calculator():
    sid = input("Student ID: ")

    total, attended, credits, effective, percentage = attendance_data(sid)

    needed = 0
    while total > 0 and ((effective + needed)/(total + needed))*100 < 75:
        needed += 1

    print("Current %:", round(percentage,2))
    print("Classes needed for 75%:", needed)

def menu():
    while True:
        print("\nKTU Attendance Predictor - Phase 2")
        print("1. Student Report")
        print("2. Subject-wise Report")
        print("3. Attendance Graph")
        print("4. Shortage Report")
        print("5. Recovery Calculator")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            student_report()
        elif choice == "2":
            subject_wise_report()
        elif choice == "3":
            attendance_graph()
        elif choice == "4":
            shortage_report()
        elif choice == "5":
            recovery_calculator()
        elif choice == "6":
            break

if __name__ == "__main__":
    menu()
