import joblib
import pandas as pd


# Load the trained model
model = joblib.load("model.pkl")


# Example student data
student = pd.DataFrame({
    "cgpa": [8.2],
    "aptitude_score": [78],
    "technical_score": [82],
    "communication_score": [75],
    "projects": [3],
    "internship": [1],
    "certifications": [4],
    "backlogs": [0]
})


# Generate prediction
prediction = model.predict(student)[0]


# Generate probability
probability = model.predict_proba(student)[0][1]


# Convert prediction to readable result
if prediction == 1:
    result = "Placed"
else:
    result = "Not Placed"


print("=" * 50)
print("PLACEMENT PREDICTION TEST")
print("=" * 50)

print("\nStudent Information:")
print(student.to_string(index=False))

print("\nPrediction:", result)
print(f"Placement Probability: {probability:.2%}")

print("\n" + "=" * 50)
print("MODEL TEST COMPLETED")
print("=" * 50)