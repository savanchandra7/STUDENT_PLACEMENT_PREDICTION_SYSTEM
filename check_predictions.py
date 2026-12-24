import sqlite3


DATABASE_PATH = "database/placement.db"


connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()


cursor.execute("""
    SELECT
        prediction_id,
        student_id,
        prediction,
        probability,
        prediction_date
    FROM predictions
    ORDER BY prediction_id DESC
""")


predictions = cursor.fetchall()

connection.close()


print("=" * 60)
print("SAVED PREDICTIONS")
print("=" * 60)


if predictions:

    for prediction in predictions:
        print(
            f"Prediction ID : {prediction[0]}\n"
            f"Student ID    : {prediction[1]}\n"
            f"Prediction    : {prediction[2]}\n"
            f"Probability   : {prediction[3]:.2%}\n"
            f"Date          : {prediction[4]}\n"
        )
        print("-" * 60)

else:

    print("No predictions found.")


print("=" * 60)
print("PREDICTION VERIFICATION COMPLETED")
print("=" * 60)