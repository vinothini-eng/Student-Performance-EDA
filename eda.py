
# STUDENT PERFORMANCE - EDA PROJECT

# 1. Import libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 2. Load dataset

df = pd.read_csv("dataset.csv")

print("\nDATASET LOADED SUCCESSFULLY")
print(df.head())

# 3. Initial data inspection

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN INFORMATION ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

# 4. Data cleaning

df = df.drop_duplicates()

numeric_columns = ["Study_Hours", "Attendance", "Marks"]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

df["Department"] = df["Department"].fillna(
    df["Department"].mode()[0]
)

print("\n--- AFTER DATA CLEANING ---")
print(df.isnull().sum())

# 5. Descriptive statistics

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

print("\n--- DEPARTMENT COUNT ---")
print(df["Department"].value_counts())

# 6. Department-wise analysis

department_analysis = df.groupby("Department").agg(
    Average_Marks=("Marks", "mean"),
    Average_Attendance=("Attendance", "mean"),
    Average_Study_Hours=("Study_Hours", "mean"),
    Student_Count=("Marks", "count")
)

print("\n--- DEPARTMENT PERFORMANCE ---")
print(department_analysis.round(2))

# 7. Create charts folder

os.makedirs("charts", exist_ok=True)

sns.set_style("whitegrid")

# Chart 1: Marks distribution

plt.figure(figsize=(8, 5))
sns.histplot(df["Marks"], bins=10, kde=True)
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.savefig("charts/marks_distribution.png")
plt.show()
plt.close()

# Chart 2: Study hours vs marks

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Marks",
    hue="Department"
)
plt.title("Study Hours vs Marks")
plt.savefig("charts/study_hours_vs_marks.png")
plt.show()
plt.close()

# Chart 3: Attendance vs marks

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Attendance",
    y="Marks"
)
plt.title("Attendance vs Marks")
plt.savefig("charts/attendance_vs_marks.png")
plt.show()
plt.close()

# Chart 4: Department-wise marks

plt.figure(figsize=(8, 5))
sns.boxplot(
    data=df,
    x="Department",
    y="Marks"
)
plt.title("Department-wise Marks Comparison")
plt.savefig("charts/department_marks.png")
plt.show()
plt.close()

# Chart 5: Correlation heatmap

plt.figure(figsize=(7, 5))
sns.heatmap(
    df[["Study_Hours", "Attendance", "Marks"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.savefig("charts/correlation_heatmap.png")
plt.show()
plt.close()

# 8. Key findings

print("\n--- KEY FINDINGS ---")

print("Average Marks:", round(df["Marks"].mean(), 2))

print("Average Study Hours:",
      round(df["Study_Hours"].mean(), 2))

print("Average Attendance:",
      round(df["Attendance"].mean(), 2))

print("Highest Average Marks Department:",
      department_analysis["Average_Marks"].idxmax())

print("Study Hours and Marks Correlation:",
      round(df["Study_Hours"].corr(df["Marks"]), 2))

print("Attendance and Marks Correlation:",
      round(df["Attendance"].corr(df["Marks"]), 2))

# 9. Save cleaned dataset

df.to_csv("student_performance_cleaned.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")

print("\nSTUDENT PERFORMANCE EDA COMPLETED!")
