
# KTU Attendance Predictor - Phase 3
# AI Attendance Prediction using scikit-learn

import csv
import os
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

ATTENDANCE_FILE = "attendance.csv"
LEAVES_FILE = "leaves.csv"

def load_data():
    records = []

    if not os.path.exists(ATTENDANCE_FILE):
        print("attendance.csv not found")
        return pd.DataFrame()

    leave_map = {}

    if os.path.exists(LEAVES_FILE):
        with open(LEAVES_FILE, newline="") as f:
            for row in csv.DictReader(f):
                sid = row["student_id"]
                leave_map[sid] = leave_map.get(sid, 0) + int(row["approved_classes"])

    with open(ATTENDANCE_FILE, newline="") as f:
        for row in csv.DictReader(f):
            sid = row["student_id"]
            total = int(row["total_classes"])
            attended = int(row["attended_classes"])
            credits = leave_map.get(sid, 0)

            current_percentage = ((attended + credits) / total) * 100 if total else 0

            # Simple training target for MVP
            predicted_end_sem = min(100, current_percentage + 5)

            records.append([
                total,
                attended,
                credits,
                current_percentage,
                predicted_end_sem
            ])

    return pd.DataFrame(
        records,
        columns=[
            "total_classes",
            "attended_classes",
            "leave_credits",
            "current_percentage",
            "target_percentage"
        ]
    )

def train_model(df):
    X = df[
        [
            "total_classes",
            "attended_classes",
            "leave_credits",
            "current_percentage"
        ]
    ]

    y = df["target_percentage"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    return model

def risk_level(percent):
    if percent >= 85:
        return "SAFE"
    elif percent >= 75:
        return "MODERATE"
    return "HIGH RISK"

def predict_student(model):
    total = int(input("Total Classes: "))
    attended = int(input("Attended Classes: "))
    credits = int(input("Leave Credits: "))

    current_percentage = ((attended + credits) / total) * 100

    prediction = model.predict([[
        total,
        attended,
        credits,
        current_percentage
    ]])[0]

    print("\n===== AI PREDICTION =====")
    print("Current Attendance:", round(current_percentage, 2), "%")
    print("Predicted Semester-End Attendance:", round(prediction, 2), "%")
    print("Risk Level:", risk_level(prediction))
    print(
        "Eligibility:",
        "Eligible" if prediction >= 75 else "Not Eligible"
    )

    if prediction < 75:
        print("Recommendation: Attend all upcoming classes.")
    elif prediction < 85:
        print("Recommendation: Avoid unnecessary absences.")
    else:
        print("Recommendation: Attendance is healthy.")

def main():
    print("Loading attendance data...")

    df = load_data()

    if len(df) < 5:
        print("Need at least 5 attendance records for training.")
        return

    model = train_model(df)

    while True:
        print("\nKTU Attendance Predictor - Phase 3")
        print("1. Predict Attendance")
        print("2. Exit")

        choice = input("Choose: ")

        if choice == "1":
            predict_student(model)
        elif choice == "2":
            break

if __name__ == "__main__":
    main()
