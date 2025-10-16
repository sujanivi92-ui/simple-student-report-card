# ==============================================
# Simple Student Report Card
# Concepts: print(), variables, datatypes, input(), type(), f-string
# ==============================================

# Get student details
name = input("Enter student's name: ")
student_class = input("Enter class/grade: ")

# Get marks for three subjects
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))

# Calculate total and percentage
total_marks = subject1 + subject2 + subject3
percentage = (total_marks / 300) * 100  # assuming each subject is out of 100

# Determine grade (optional enhancement)
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Display formatted report card
print("\n========== STUDENT REPORT CARD ==========")
print(f"Name       : {name}")
print(f"Class      : {student_class}")
print("------------------------------------------")
print(f"Subject 1  : {subject1}")
print(f"Subject 2  : {subject2}")
print(f"Subject 3  : {subject3}")
print("------------------------------------------")
print(f"Total Marks: {total_marks} / 300")
print(f"Percentage : {percentage:.2f}%")
print(f"Grade      : {grade}")
print("==========================================")
