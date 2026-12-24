import pandas as pd
from sklearn.model_selection import train_test_split


# ---------------------------------------------------------
# 1. Load the dataset
# ---------------------------------------------------------

df = pd.read_csv("placement_dataset.csv")

print("=" * 60)
print("DATA PREPROCESSING")
print("=" * 60)

print("\nOriginal dataset shape:")
print(df.shape)


# ---------------------------------------------------------
# 2. Select ML features
# ---------------------------------------------------------

feature_columns = [
    "cgpa",
    "aptitude_score",
    "technical_score",
    "communication_score",
    "projects",
    "internship",
    "certifications",
    "backlogs"
]

X = df[feature_columns].copy()

# Target variable
y = df["placement_status"].copy()


# ---------------------------------------------------------
# 3. Encode Internship
# ---------------------------------------------------------
# Yes = 1
# No  = 0

X["internship"] = X["internship"].map({
    "Yes": 1,
    "No": 0
})


# ---------------------------------------------------------
# 4. Encode target variable
# ---------------------------------------------------------
# Placed     = 1
# Not Placed = 0

y = y.map({
    "Placed": 1,
    "Not Placed": 0
})


# ---------------------------------------------------------
# 5. Train/Test Split
# ---------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ---------------------------------------------------------
# 6. Display results
# ---------------------------------------------------------

print("\nML FEATURES:")
print(X.columns.tolist())

print("\nTarget variable:")
print("placement_status")

print("\nEncoded feature sample:")
print(X.head())

print("\nEncoded target sample:")
print(y.head())

print("\nTraining data shape:")
print(X_train.shape)

print("\nTesting data shape:")
print(X_test.shape)

print("\nTraining target distribution:")
print(y_train.value_counts())

print("\nTesting target distribution:")
print(y_test.value_counts())


print("\n" + "=" * 60)
print("PREPROCESSING COMPLETED")
print("=" * 60)