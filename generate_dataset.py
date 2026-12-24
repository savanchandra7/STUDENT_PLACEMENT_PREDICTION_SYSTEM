import pandas as pd
import numpy as np


# Make the dataset reproducible
np.random.seed(42)

# Number of students
num_students = 150


# Generate basic student information
student_ids = np.arange(1, num_students + 1)

names = [
    f"Student_{i:03d}"
    for i in range(1, num_students + 1)
]


# Generate academic and skill-related features
cgpa = np.round(
    np.random.uniform(5.0, 9.8, num_students),
    2
)

aptitude_score = np.random.randint(
    40, 96, num_students
)

technical_score = np.random.randint(
    40, 96, num_students
)

communication_score = np.random.randint(
    45, 96, num_students
)

projects = np.random.randint(
    0, 7, num_students
)

internship = np.random.choice(
    ["Yes", "No"],
    num_students,
    p=[0.45, 0.55]
)

certifications = np.random.randint(
    0, 7, num_students
)

backlogs = np.random.randint(
    0, 5, num_students
)


# ---------------------------------------------------------
# Generate a placement tendency score
# ---------------------------------------------------------
# This is used only to create a reasonable synthetic
# target variable. It is NOT real placement data.
# ---------------------------------------------------------

placement_score = (
    cgpa * 8
    + aptitude_score * 0.20
    + technical_score * 0.25
    + communication_score * 0.15
    + projects * 2.5
    + (internship == "Yes") * 8
    + certifications * 1.5
    - backlogs * 6
)


# Add a small amount of randomness
placement_score += np.random.normal(
    0,
    5,
    num_students
)


# Determine placement status
placement_status = np.where(
    placement_score >= 105,
    "Placed",
    "Not Placed"
)


# Create the DataFrame
df = pd.DataFrame({
    "student_id": student_ids,
    "name": names,
    "cgpa": cgpa,
    "aptitude_score": aptitude_score,
    "technical_score": technical_score,
    "communication_score": communication_score,
    "projects": projects,
    "internship": internship,
    "certifications": certifications,
    "backlogs": backlogs,
    "placement_status": placement_status
})


# Save the dataset
df.to_csv(
    "placement_dataset.csv",
    index=False
)


# Display basic information
print("Dataset created successfully!")
print(f"Number of records: {len(df)}")
print("\nPlacement distribution:")
print(df["placement_status"].value_counts())

print("\nFirst 5 records:")
print(df.head())

print("\nDataset saved as: placement_dataset.csv")