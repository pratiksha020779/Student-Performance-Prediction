
import pandas as pd
import numpy as np

# Reproducible sample data
np.random.seed(42)

number_of_students = 500

# Generate independent student details
study_hours = np.random.uniform(1, 8, number_of_students)
attendance = np.random.uniform(50, 100, number_of_students)
previous_marks = np.random.uniform(30, 95, number_of_students)
sleep_hours = np.random.uniform(5, 9, number_of_students)
assignments = np.random.randint(0, 11, number_of_students)

# Generate sample final marks
noise = np.random.normal(0, 3, number_of_students)

final_marks = (
    5
    + (study_hours * 2.5)
    + (attendance * 0.15)
    + (previous_marks * 0.35)
    + (sleep_hours * 0.5)
    + (assignments * 1.5)
    + noise
)

# Keep marks between 0 and 100
final_marks = np.clip(final_marks, 0, 100)

# Create dataset
data = pd.DataFrame({
    "study_hours": study_hours.round(2),
    "attendance": attendance.round(2),
    "previous_marks": previous_marks.round(2),
    "sleep_hours": sleep_hours.round(2),
    "assignments_completed": assignments,
    "final_marks": final_marks.round(2)
})

# Save CSV
data.to_csv("data.csv", index=False)

print("Dataset created successfully!")
print("Total student records:", len(data))
print(data.head())
