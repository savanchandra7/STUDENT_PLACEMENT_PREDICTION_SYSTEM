import pandas as pd


# Load dataset
df = pd.read_csv("placement_dataset.csv")


print("=" * 60)
print("DATASET VALIDATION")
print("=" * 60)


# Validate CGPA
print("\n1. CGPA RANGE")
print("Minimum:", df["cgpa"].min())
print("Maximum:", df["cgpa"].max())

if df["cgpa"].between(0, 10).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate aptitude score
print("\n2. APTITUDE SCORE RANGE")
print("Minimum:", df["aptitude_score"].min())
print("Maximum:", df["aptitude_score"].max())

if df["aptitude_score"].between(0, 100).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate technical score
print("\n3. TECHNICAL SCORE RANGE")
print("Minimum:", df["technical_score"].min())
print("Maximum:", df["technical_score"].max())

if df["technical_score"].between(0, 100).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate communication score
print("\n4. COMMUNICATION SCORE RANGE")
print("Minimum:", df["communication_score"].min())
print("Maximum:", df["communication_score"].max())

if df["communication_score"].between(0, 100).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate projects
print("\n5. PROJECT COUNT")
print("Minimum:", df["projects"].min())
print("Maximum:", df["projects"].max())

if df["projects"].between(0, 10).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate certifications
print("\n6. CERTIFICATION COUNT")
print("Minimum:", df["certifications"].min())
print("Maximum:", df["certifications"].max())

if df["certifications"].between(0, 10).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate backlogs
print("\n7. BACKLOG COUNT")
print("Minimum:", df["backlogs"].min())
print("Maximum:", df["backlogs"].max())

if df["backlogs"].between(0, 10).all():
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate internship values
print("\n8. INTERNSHIP VALUES")
print(df["internship"].unique())

if set(df["internship"].unique()).issubset({"Yes", "No"}):
    print("Status: VALID")
else:
    print("Status: INVALID")


# Validate placement values
print("\n9. PLACEMENT STATUS VALUES")
print(df["placement_status"].unique())

if set(df["placement_status"].unique()).issubset(
    {"Placed", "Not Placed"}
):
    print("Status: VALID")
else:
    print("Status: INVALID")


print("\n" + "=" * 60)
print("DATASET VALIDATION COMPLETED")
print("=" * 60)