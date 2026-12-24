# Student Placement Prediction and Analytics System

## Project Overview

The Student Placement Prediction and Analytics System is a
Machine Learning based application designed to predict student
placement outcomes using academic performance, aptitude,
technical skills, communication skills, project experience,
internship experience, certifications, and backlogs.

The system also provides student record management,
prediction history, and placement analytics.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- SQLite
- Joblib

## Machine Learning Models

The following classification algorithms were compared:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. K-Nearest Neighbors

### Selected Model

Logistic Regression was selected based on the highest F1-score
obtained during model comparison.

Test-set results:

- Accuracy: 90.00%
- Precision: 91.67%
- Recall: 84.62%
- F1-Score: 88.00%

## Dataset

The project uses a synthetic academic dataset containing
150 student records.

Features include:

- CGPA
- Aptitude Score
- Technical Score
- Communication Score
- Projects
- Internship
- Certifications
- Backlogs

Target variable:

- Placement Status

The dataset is intended for educational and demonstration
purposes.

## Application Features

- Student Registration
- Student Records
- Placement Prediction
- Prediction Probability
- Prediction History
- Placement Analytics
- Input Validation
- SQLite Database Storage

## How to Run

Activate the virtual environment:

```powershell
venv\Scripts\activate