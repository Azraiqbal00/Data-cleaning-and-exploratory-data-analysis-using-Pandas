import pandas as pd
import numpy as np

data = {
    'Student_ID': [101, 102, 103, 104, 105, 106, 102],
    'Name': ['Aarav', 'Diya', 'Kabir', 'Meera', 'Rohan', 'Ananya', 'Diya'],
    'Department': ['CSE', 'ECE', 'CSE', 'IT', 'CSE', 'AI&DS', 'ECE'],
    'Attendance_Pct': [92.0, 85.5, np.nan, 78.0, 95.0, 88.5, 85.5],
    'Marks': [88, 91, 76, np.nan, 94, 84, 91]
}

df = pd.DataFrame(data)
print("Raw Dataset:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates()

df['Attendance_Pct'] = df['Attendance_Pct'].fillna(df['Attendance_Pct'].mean()).round(2)
df['Marks'] = df['Marks'].fillna(df['Marks'].mean()).round(2)

print("\nCleaned Dataset:")
print(df)

print("\nSummary Statistics:")
print(df.describe())

print("\nDepartment-wise Average Marks:")
print(df.groupby('Department')['Marks'].mean().round(2))

print("\nStudents with Marks above 85:")
print(df[df['Marks'] > 85][['Student_ID', 'Name', 'Department', 'Marks']])