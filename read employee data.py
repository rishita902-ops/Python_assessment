# Pandas program to read employee data from CSV file
# and display department-wise average salary
# and highest salary employee

import pandas as pd

# Read CSV file
df = pd.read_csv("employees.csv")

# Display employee data
print("Employee Data:\n")
print(df)

# Department-wise average salary
avg_salary = df.groupby("Department")["Salary"].mean()

print("\nDepartment-wise Average Salary:\n")
print(avg_salary)

# Find employee with highest salary
highest_salary_employee = df.loc[df["Salary"].idxmax()]

print("\nEmployee with Highest Salary:\n")
print(highest_salary_employee)