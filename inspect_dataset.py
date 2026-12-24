import pandas as pd


# Load the dataset
df = pd.read_csv("placement_dataset.csv")


print("=" * 60)
print("STUDENT PLACEMENT DATASET INSPECTION")
print("=" * 60)


# 1. Dataset shape
print("\n1. DATASET SHAPE")
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")


# 2. Column names
print("\n2. COLUMN NAMES")
for column in df.columns:
    print("-", column)


# 3. Data types
print("\n3. DATA TYPES")
print(df.dtypes)


# 4. Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())


# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Number of duplicate rows:", df.duplicated().sum())


# 6. Numerical statistics
print("\n6. NUMERICAL STATISTICS")
print(df.describe())


# 7. Placement distribution
print("\n7. PLACEMENT DISTRIBUTION")
print(df["placement_status"].value_counts())


# 8. Internship distribution
print("\n8. INTERNSHIP DISTRIBUTION")
print(df["internship"].value_counts())


print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)