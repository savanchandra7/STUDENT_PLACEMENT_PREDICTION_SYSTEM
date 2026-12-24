
import sqlite3
import shutil
from pathlib import Path
from datetime import datetime


# ---------------------------------------------------------
# Database configuration
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATABASE_DIR = BASE_DIR / "database"
DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "placement.db"


# ---------------------------------------------------------
# Database connection
# ---------------------------------------------------------

def get_connection():
    return sqlite3.connect(DATABASE_PATH)


# ---------------------------------------------------------
# Create database and tables
# ---------------------------------------------------------

def create_database():

    with get_connection() as connection:

        cursor = connection.cursor()

        # Students table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                cgpa REAL NOT NULL,
                aptitude_score REAL NOT NULL,
                technical_score REAL NOT NULL,
                communication_score REAL NOT NULL,
                projects INTEGER NOT NULL,
                internship TEXT NOT NULL,
                certifications INTEGER NOT NULL,
                backlogs INTEGER NOT NULL
            )
        """)

        # Predictions table
        # No foreign key: historical predictions must survive
        # even if the original student record is deleted.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS predictions (
                prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                prediction TEXT NOT NULL,
                probability REAL NOT NULL,
                prediction_date TEXT NOT NULL
            )
        """)

        connection.commit()

        # Check whether an older predictions table still
        # contains a foreign key to the students table.
        foreign_keys = cursor.execute(
            "PRAGMA foreign_key_list(predictions)"
        ).fetchall()

    # -----------------------------------------------------
    # Safely migrate an existing database if necessary
    # -----------------------------------------------------

    if foreign_keys:

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_path = DATABASE_DIR / (
            f"placement_backup_{timestamp}.db"
        )

        # Create a backup before changing the table.
        shutil.copy2(DATABASE_PATH, backup_path)

        with get_connection() as connection:

            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE predictions_new (
                    prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id INTEGER NOT NULL,
                    prediction TEXT NOT NULL,
                    probability REAL NOT NULL,
                    prediction_date TEXT NOT NULL
                )
            """)

            # Copy every existing prediction.
            cursor.execute("""
                INSERT INTO predictions_new (
                    prediction_id,
                    student_id,
                    prediction,
                    probability,
                    prediction_date
                )
                SELECT
                    prediction_id,
                    student_id,
                    prediction,
                    probability,
                    prediction_date
                FROM predictions
            """)

            cursor.execute("DROP TABLE predictions")

            cursor.execute("""
                ALTER TABLE predictions_new
                RENAME TO predictions
            """)

            connection.commit()

        print("Database migration completed.")
        print(f"Backup created at: {backup_path}")


# ---------------------------------------------------------
# Add student
# ---------------------------------------------------------

def add_student(
    student_id,
    name,
    cgpa,
    aptitude_score,
    technical_score,
    communication_score,
    projects,
    internship,
    certifications,
    backlogs
):

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students (
                student_id,
                name,
                cgpa,
                aptitude_score,
                technical_score,
                communication_score,
                projects,
                internship,
                certifications,
                backlogs
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_id,
            name,
            cgpa,
            aptitude_score,
            technical_score,
            communication_score,
            projects,
            internship,
            certifications,
            backlogs
        ))

        return cursor.rowcount


# ---------------------------------------------------------
# Get all students
# ---------------------------------------------------------

def get_students():

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                student_id,
                name,
                cgpa,
                aptitude_score,
                technical_score,
                communication_score,
                projects,
                internship,
                certifications,
                backlogs
            FROM students
            ORDER BY student_id
        """)

        return cursor.fetchall()


# ---------------------------------------------------------
# Update student
# ---------------------------------------------------------

def update_student(
    student_id,
    name,
    cgpa,
    aptitude_score,
    technical_score,
    communication_score,
    projects,
    internship,
    certifications,
    backlogs
):

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE students
            SET
                name = ?,
                cgpa = ?,
                aptitude_score = ?,
                technical_score = ?,
                communication_score = ?,
                projects = ?,
                internship = ?,
                certifications = ?,
                backlogs = ?
            WHERE student_id = ?
        """, (
            name,
            cgpa,
            aptitude_score,
            technical_score,
            communication_score,
            projects,
            internship,
            certifications,
            backlogs,
            student_id
        ))

        return cursor.rowcount


# ---------------------------------------------------------
# Delete student only
# ---------------------------------------------------------

def delete_student(student_id):

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM students
            WHERE student_id = ?
        """, (student_id,))

        # Predictions are intentionally not deleted.
        return cursor.rowcount


# ---------------------------------------------------------
# Save prediction
# ---------------------------------------------------------

def save_prediction(
    student_id,
    prediction,
    probability
):

    prediction_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO predictions (
                student_id,
                prediction,
                probability,
                prediction_date
            )
            VALUES (?, ?, ?, ?)
        """, (
            student_id,
            prediction,
            probability,
            prediction_date
        ))

        return cursor.rowcount


# ---------------------------------------------------------
# Get prediction history
# ---------------------------------------------------------

def get_predictions():

    with get_connection() as connection:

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

        return cursor.fetchall()


# ---------------------------------------------------------
# Initialize database
# ---------------------------------------------------------

if __name__ == "__main__":

    create_database()

    print("Database initialized successfully!")
    print(f"Database location: {DATABASE_PATH}")
