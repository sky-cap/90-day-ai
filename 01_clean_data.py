import pandas as pd

# Load CSV File
df = pd.read_csv('messy_students.csv')

print("\n--- Original Data ---")
print(df)

print("\n--- Basic Info ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())

# Handle Missing Values
df['age'] = df['age'].fillna(df['age'].mean())
df['study_hours'] = df['study_hours'].fillna(df['study_hours'].mean())
df['quiz_score'] = df['quiz_score'].fillna(df['quiz_score'].mean())

# COnvert yes/no into 1/0
df['passed'] = df['passed'].map({
    'yes': 1,
    'no': 0
})


print("\n--- Cleaned Data ---")
print(df)

print("\n--- Summary Statistics ---")
print(df.describe())

# Save cleaned file
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned data saved as cleaned_students.csv")