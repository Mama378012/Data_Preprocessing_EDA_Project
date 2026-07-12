import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/raw_dataset.csv")

print("Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Fill numerical missing values
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill categorical missing values
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Drop Cabin column (too many missing values)
if 'Cabin' in df.columns:
    df.drop('Cabin', axis=1, inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Save cleaned dataset
df.to_csv("data/cleaned_dataset.csv", index=False)

print("\nCleaning Completed!")
print("Cleaned Dataset Saved.") 