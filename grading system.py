# Python program for grading system using nested if-else

# Input marks of five subjects
s1 = float(input("Enter marks of Subject 1: "))
s2 = float(input("Enter marks of Subject 2: "))
s3 = float(input("Enter marks of Subject 3: "))
s4 = float(input("Enter marks of Subject 4: "))
s5 = float(input("Enter marks of Subject 5: "))

# Calculate total and percentage
total = s1 + s2 + s3 + s4 + s5
percentage = total / 5

print("\nTotal Marks =", total)
print("Percentage =", percentage, "%")

# Assign grade using nested if-else
if percentage >= 90:
    grade = "A+"
    scholarship = "Yes"
else:
    if percentage >= 75:
        grade = "A"
        scholarship = "Yes"
    else:
        if percentage >= 60:
            grade = "B"
            scholarship = "No"
        else:
            if percentage >= 40:
                grade = "C"
                scholarship = "No"
            else:
                grade = "Fail"
                scholarship = "No"

# Display result
print("Grade =", grade)
print("Scholarship Qualified =", scholarship)