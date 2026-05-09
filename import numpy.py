import numpy as np
import pandas as pd

# Generate NumPy array of student marks
marks = np.array([
    [85, 78, 92],
    [88, 74, 81],
    [90, 89, 95],
    [76, 85, 80],
    [91, 87, 84]
])

# Convert NumPy array into Pandas DataFrame
subjects = ["Math", "Science", "English"]

df = pd.DataFrame(marks, columns=subjects)

# Display DataFrame
print("Student Marks DataFrame:\n")
print(df)

# Highest marks in each subject
print("\nHighest Marks in Each Subject:")
print(df.max())

# Average marks in each subject
print("\nAverage Marks in Each Subject:")
print(df.mean())

# Subject-wise statistics
print("\nSubject-wise Statistics:")
print(df.describe())