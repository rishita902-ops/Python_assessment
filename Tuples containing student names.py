# Tuples containing student names for different courses
python_course = ("Aman", "Riya", "Karan", "Neha", "Priya")
java_course = ("Riya", "Priya", "Rahul", "Aman", "Simran")
dbms_course = ("Karan", "Aman", "Priya", "Vikas")

# Convert tuples into sets
python_set = set(python_course)
java_set = set(java_course)
dbms_set = set(dbms_course)

# Find students enrolled in multiple courses
multiple_courses = (python_set & java_set) | \
                   (python_set & dbms_set) | \
                   (java_set & dbms_set)

# Display results
print("Students in Python Course:", python_set)
print("Students in Java Course:", java_set)
print("Students in DBMS Course:", dbms_set)

print("\nStudents enrolled in multiple courses:")
print(multiple_courses)