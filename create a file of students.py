# Python program to create a file of student marks,
# read the file, and display topper, average marks,
# and students scoring below average

# Create and write data into file
file = open("students.txt", "w")

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    file.write(name + "," + str(marks) + "\n")

file.close()

# Read data from file
file = open("students.txt", "r")

students = []
total_marks = 0

for line in file:
    data = line.strip().split(",")

    name = data[0]
    marks = float(data[1])

    students.append((name, marks))
    total_marks += marks

file.close()

# Calculate average marks
average = total_marks / len(students)

# Find topper
topper = students[0]

for student in students:
    if student[1] > topper[1]:
        topper = student

# Display results
print("\nAverage Marks =", average)

print("\nTopper:")
print("Name:", topper[0], "| Marks:", topper[1])

print("\nStudents Scoring Below Average:")

for student in students:
    if student[1] < average:
        print(student[0], ":", student[1])