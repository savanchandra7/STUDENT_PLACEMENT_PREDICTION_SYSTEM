import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# ---------------------------------------------------------
# 1. Load dataset
# ---------------------------------------------------------

df = pd.read_csv("placement_dataset.csv")


# ---------------------------------------------------------
# 2. Define ML features and target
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

y = df["placement_status"].map({
    "Placed": 1,
    "Not Placed": 0
})


# ---------------------------------------------------------
# 3. Encode internship
# ---------------------------------------------------------

X["internship"] = X["internship"].map({
    "Yes": 1,
    "No": 0
})


# ---------------------------------------------------------
# 4. Train/Test Split
# ---------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ---------------------------------------------------------
# 5. Define models
# ---------------------------------------------------------

models = {
    "Logistic Regression": Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(random_state=42, max_iter=1000))
    ]),

    "Decision Tree": Pipeline([
        ("model", DecisionTreeClassifier(
            random_state=42,
            max_depth=5
        ))
    ]),

    "Random Forest": Pipeline([
        ("model", RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=6
        ))
    ]),

    "K-Nearest Neighbors": Pipeline([
        ("scaler", StandardScaler()),
        ("model", KNeighborsClassifier(n_neighbors=5))
    ])
}


# ---------------------------------------------------------
# 6. Train and evaluate models
# ---------------------------------------------------------

results = []

print("=" * 70)
print("STUDENT PLACEMENT ML MODEL COMPARISON")
print("=" * 70)

for name, model in models.items():

    # Train
    model.fit(X_train, y_train)

    # Predict
    y_pred = model.predict(X_test)

    # Metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-Score": f1
    })

    print(f"\n{name}")
    print("-" * 40)
    print(f"Accuracy : {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall   : {recall:.4f}")
    print(f"F1-Score : {f1:.4f}")


# ---------------------------------------------------------
# 7. Create comparison table
# ---------------------------------------------------------

results_df = pd.DataFrame(results)

print("\n" + "=" * 70)
print("MODEL COMPARISON")
print("=" * 70)

print(results_df.to_string(index=False))


# ---------------------------------------------------------
# 8. Select best model using F1-score
# ---------------------------------------------------------

best_model_name = results_df.loc[
    results_df["F1-Score"].idxmax(),
    "Model"
]

best_model = models[best_model_name]


print("\n" + "=" * 70)
print("BEST MODEL")
print("=" * 70)

print("Selected model:", best_model_name)


# ---------------------------------------------------------
# 9. Save the complete preprocessing + model pipeline
# ---------------------------------------------------------

joblib.dump(
    best_model,
    "model.pkl"
)

print("\nModel saved successfully as: model.pkl")

print("\n" + "=" * 70)
print("MODEL TRAINING COMPLETED")
print("=" * 70)