Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:\Users\Vinothini\Desktop\python programs triaining  period\reports\eda.py

DATASET LOADED SUCCESSFULLY
   Study_Hours  Attendance Department  Marks
0            2          60        CSE     45
1            4          75        ECE     58
2            6          85         IT     75
3            3          65        EEE     50
4            8          95        CSE     92

--- DATASET SHAPE ---
(20, 4)

--- COLUMN INFORMATION ---
<class 'pandas.DataFrame'>
RangeIndex: 20 entries, 0 to 19
Data columns (total 4 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   Study_Hours  20 non-null     int64
 1   Attendance   20 non-null     int64
 2   Department   20 non-null     str  
 3   Marks        20 non-null     int64
dtypes: int64(3), str(1)
memory usage: 831.0 bytes

--- MISSING VALUES ---
Study_Hours    0
Attendance     0
Department     0
Marks          0
dtype: int64

--- DUPLICATE ROWS ---
0

--- AFTER DATA CLEANING ---
Study_Hours    0
Attendance     0
Department     0
Marks          0
dtype: int64

--- STATISTICAL SUMMARY ---
       Study_Hours  Attendance      Marks
count     20.00000   20.000000  20.000000
mean       5.00000   78.250000  67.650000
std        2.53398   14.962673  20.298496
min        1.00000   52.000000  32.000000
25%        3.00000   67.250000  53.750000
50%        5.00000   81.000000  69.000000
75%        7.00000   90.500000  85.250000
max        9.00000   99.000000  98.000000

--- DEPARTMENT COUNT ---
Department
CSE     5
ECE     4
IT      4
EEE     4
MECH    3
Name: count, dtype: int64

--- DEPARTMENT PERFORMANCE ---
            Average_Marks  ...  Student_Count
Department                 ...               
CSE                 68.60  ...              5
ECE                 56.25  ...              4
EEE                 60.50  ...              4
IT                  86.75  ...              4
MECH                65.33  ...              3

[5 rows x 4 columns]

--- KEY FINDINGS ---
Average Marks: 67.65
Average Study Hours: 5.0
Average Attendance: 78.25
Highest Average Marks Department: IT
Study Hours and Marks Correlation: 0.99
Attendance and Marks Correlation: 0.99

CLEANED DATASET SAVED SUCCESSFULLY

STUDENT PERFORMANCE EDA COMPLETED!
