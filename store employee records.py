# Python program to store employee records in tuples
# and display employees whose salary is above average

employees = []

n = int(input("Enter number of employees: "))

# Input employee details
for i in range(n):
    print(f"\nEnter details of Employee {i + 1}")

    emp_id = int(input("Employee ID: "))
    name = input("Employee Name: ")
    salary = float(input("Employee Salary: "))

    # Store data as tuple
    employee = (emp_id, name, salary)

    employees.append(employee)

# Calculate average salary
total_salary = 0

for emp in employees:
    total_salary += emp[2]

average_salary = total_salary / n

# Display average salary
print("\nAverage Salary =", average_salary)

# Display employees with salary above average
print("\nEmployees with Salary Above Average:")

for emp in employees:
    if emp[2] > average_salary:
        print("ID:", emp[0], "| Name:", emp[1], "| Salary:", emp[2])