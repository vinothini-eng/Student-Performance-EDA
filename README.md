# Student Performance - Exploratory Data Analysis (EDA)

## Project Overview

This project focuses on performing Exploratory Data Analysis (EDA) on a Student Performance dataset using Python.

The main objective is to understand how study hours, attendance, and department are related to students' academic performance.

The project includes data inspection, data cleaning, descriptive statistics, data visualization, and identifying key insights.

## Objectives

- Understand the student performance dataset.
- Identify missing values and duplicate records.
- Perform data cleaning and preprocessing.
- Calculate descriptive statistics.
- Analyze department-wise student performance.
- Explore relationships between study hours, attendance, and marks.
- Generate meaningful visualizations and insights.

## Dataset Description

The dataset contains the following columns:

| Column | Description |
|---|---|
| Study_Hours | Number of hours spent studying |
| Attendance | Student attendance percentage |
| Department | Student department |
| Marks | Student examination marks |

**Dataset file:** `dataset.csv`

Note: This project uses a sample student dataset.

## Technologies Used

- Python 3.14.5
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Workflow

1. Import required Python libraries.
2. Load the student performance dataset.
3. Inspect dataset shape, columns, and data types.
4. Identify missing values and duplicate records.
5. Clean the dataset.
6. Perform descriptive statistical analysis.
7. Analyze department-wise performance.
8. Create data visualizations.
9. Identify key findings.
10. Export the cleaned dataset.

## Data Visualizations

The project generates five visualizations:

1. Student Marks Distribution – Understand the distribution of examination marks.
2. Study Hours vs Marks – Explore the relationship between study time and marks.
3. Attendance vs Marks – Examine the relationship between attendance and marks.
4. Department-wise Marks Comparison – Compare marks across departments.
5. Correlation Heatmap – Understand correlations between numerical variables.

## Project Structure

```text
Student-Performance-EDA/
│
├── dataset.csv
├── eda.py
├── student_performance_cleaned.csv
│
└── charts/
    ├── marks_distribution.png
    ├── study_hours_vs_marks.png
    ├── attendance_vs_marks.png
    ├── department_marks.png
    └── correlation_heatmap.png
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/vinothini-eng/Student-Performance-EDA.git
```

### 2. Navigate to the project folder

```bash
cd Student-Performance-EDA
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### 4. Run the Python file

```bash
python eda.py
```

## Expected Outputs

- Dataset inspection and summary.
- Missing-value and duplicate analysis.
- Department-wise performance statistics.
- Five data visualization charts.
- Cleaned CSV dataset.
- Key findings from the analysis.

## Key Learning Outcomes

- Practical experience with Pandas and NumPy.
- Understanding data cleaning techniques.
- Performing exploratory data analysis.
- Creating visualizations using Matplotlib and Seaborn.
- Extracting insights from structured datasets.

## Conclusion

This project demonstrates how Exploratory Data Analysis can be used to understand student academic performance. It provides insights into study hours, attendance, and department-wise marks through statistical analysis and visualizations.

## Author

Vinothini K

Aspiring Data Analyst | Python | SQL | Excel | Power BI
