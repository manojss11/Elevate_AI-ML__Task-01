import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import LabelEncoder, StandardScaler

# Load Dataset
df = pd.read_csv("Titanic-Dataset.csv")

# First 5 Rows
print(df.head())

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Missing Values Before Cleaning
print("\nMissing Values:")
print(df.isnull().sum())

# -----------------------------
# Handle Missing Values
# -----------------------------

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df.drop("Cabin", axis=1, inplace=True)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -----------------------------
# Convert Categorical Data to Numerical
# -----------------------------

encoder = LabelEncoder()

# Encode Sex column
df["Sex"] = encoder.fit_transform(df["Sex"])

# Encode Embarked column
df["Embarked"] = encoder.fit_transform(df["Embarked"])

print("\nDataset After Encoding:")
print(df.head())

# -----------------------------
# Standardize Numerical Features
# -----------------------------

scaler = StandardScaler()

df[["Age", "Fare"]] = scaler.fit_transform(df[["Age", "Fare"]])

print("\nDataset After Standardization:")
print(df.head())

# -----------------------------
# Boxplot Before Removing Outliers
# -----------------------------

plt.figure(figsize=(8,5))
sns.boxplot(data=df[["Age", "Fare"]])
plt.title("Before Removing Outliers")

plt.savefig("boxplot_before.png")

plt.show()

# -----------------------------
# Remove Outliers
# -----------------------------

for column in ["Age", "Fare"]:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df = df[(df[column] >= lower) & (df[column] <= upper)]

print("\nDataset Shape After Removing Outliers:")
print(df.shape)

# -----------------------------
# Boxplot After Removing Outliers
# -----------------------------

plt.figure(figsize=(8,5))
sns.boxplot(data=df[["Age", "Fare"]])
plt.title("After Removing Outliers")

plt.savefig("boxplot_after.png")

plt.show()

# -----------------------------
# Save Cleaned Dataset
# -----------------------------

df.to_csv("cleaned_titanic.csv", index=False)

print("\nData Cleaning & Preprocessing Completed Successfully!")