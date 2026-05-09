import pandas as pd

# Create DataFrame with student marks
data = {
    'Name': ['Aman', 'Riya', 'Karan', 'Sneha', 'Vikas'],
    'Math': [85, 78, 92, 74, 88],
    'Science': [90, 82, 89, 70, 91],
    'English': [88, 76, 95, 72, 84]
}

df = pd.DataFrame(data)

# Calculate total marks
df['Total'] = df[['Math', 'Science', 'English']].sum(axis=1)

# Calculate percentage
df['Percentage'] = (df['Total'] / 300) * 100

# Function to assign grades
def assign_grade(percentage):
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 70:
        return 'B'
    elif percentage >= 60:
        return 'C'
    else:
        return 'D'

# Apply function to assign grades
df['Grade'] = df['Percentage'].apply(assign_grade)

# Display DataFrame
print(df)