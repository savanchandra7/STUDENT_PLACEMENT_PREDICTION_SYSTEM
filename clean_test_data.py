import sqlite3


DATABASE_PATH = "database/placement.db"


connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()


# Delete test prediction first
cursor.execute("""
    DELETE FROM predictions
    WHERE student_id = 999
""")


# Delete test student
cursor.execute("""
    DELETE FROM students
    WHERE student_id = 999
""")


connection.commit()
connection.close()


print("Test data removed successfully!")