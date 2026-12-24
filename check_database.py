import sqlite3


DATABASE_PATH = "database/placement.db"


# Connect to database
connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()


# Get all tables
cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

tables = cursor.fetchall()


print("=" * 50)
print("DATABASE TABLES")
print("=" * 50)

for table in tables:
    print("-", table[0])


# Check columns of students table
print("\nSTUDENTS TABLE COLUMNS")
print("-" * 30)

cursor.execute("PRAGMA table_info(students)")

students_columns = cursor.fetchall()

for column in students_columns:
    print("-", column[1], "|", column[2])


# Check columns of predictions table
print("\nPREDICTIONS TABLE COLUMNS")
print("-" * 30)

cursor.execute("PRAGMA table_info(predictions)")

predictions_columns = cursor.fetchall()

for column in predictions_columns:
    print("-", column[1], "|", column[2])


connection.close()


print("\n" + "=" * 50)
print("DATABASE VERIFICATION COMPLETED")
print("=" * 50)