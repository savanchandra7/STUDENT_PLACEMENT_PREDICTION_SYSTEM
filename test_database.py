from database import (
    create_database,
    add_student,
    get_students,
    save_prediction,
    get_predictions
)


# ---------------------------------------------------------
# Initialize database
# ---------------------------------------------------------

create_database()


# ---------------------------------------------------------
# Add a test student
# ---------------------------------------------------------

add_student(
    student_id=999,
    name="Test Student",
    cgpa=8.2,
    aptitude_score=78,
    technical_score=82,
    communication_score=75,
    projects=3,
    internship="Yes",
    certifications=4,
    backlogs=0
)

print("Test student added successfully!")


# ---------------------------------------------------------
# Display students
# ---------------------------------------------------------

students = get_students()

print("\nSTUDENTS")
print("-" * 50)

for student in students:
    print(student)


# ---------------------------------------------------------
# Save a test prediction
# ---------------------------------------------------------

save_prediction(
    student_id=999,
    prediction="Placed",
    probability=0.9961
)

print("\nTest prediction saved successfully!")


# ---------------------------------------------------------
# Display predictions
# ---------------------------------------------------------

predictions = get_predictions()

print("\nPREDICTIONS")
print("-" * 50)

for prediction in predictions:
    print(prediction)


print("\nDatabase function test completed successfully!")