# Step 1: Create a dictionary of student marks
student_marks = {
    "Ali": 85,
    "Ravi": 90,
    "Sara": 78,
    "Kiran": 92,
    "John": 88
}

# Step 2: Ask the user for a student name
name = input("Enter the student's name: ")

# Step 3 & 4: Retrieve marks or show not found message
if name in student_marks:
    print(f"{name}'s marks are: {student_marks[name]}")
else:
    print("Student not found in the record.")
