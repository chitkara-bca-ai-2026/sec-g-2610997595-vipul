# Lab 08 - School Result Processing

# Display heading
print("==============================================")
print("           SCHOOL RESULT PROCESSING")
print("==============================================")

# Accept student details
name = input("Enter Student Name : ")
roll_no = input("Enter Roll Number  : ")

# Input marks for 5 subjects
marks = []

print("\n--- Enter Marks for 5 Subjects (0-100) ---")

for i in range(1, 6):
    mark = float(input(f"Enter marks for Subject {i}: "))

    # Validate marks
    if mark < 0 or mark > 100:
        print("Error: Marks must be between 0 and 100.")
        exit()

    marks.append(mark)

# Calculate total and percentage
total = sum(marks)
percentage = (total / 500) * 100

# Check passing status
failed = False

for mark in marks:
    if mark < 40:
        failed = True

# Assign result, grade and remarks
if failed:
    result = "FAIL"
    grade = "F"
    remarks = "Failed in one or more subjects"

elif percentage >= 90:
    result = "PASS"
    grade = "A+"
    remarks = "Outstanding"

elif percentage >= 80:
    result = "PASS"
    grade = "A"
    remarks = "Excellent"

elif percentage >= 70:
    result = "PASS"
    grade = "B"
    remarks = "Very Good"

elif percentage >= 60:
    result = "PASS"
    grade = "C"
    remarks = "Good"

elif percentage >= 50:
    result = "PASS"
    grade = "D"
    remarks = "Satisfactory"

elif percentage >= 40:
    result = "PASS"
    grade = "E"
    remarks = "Pass"

else:
    result = "FAIL"
    grade = "F"
    remarks = "Fail"

# Display student report card
print("\n==============================================")
print("              STUDENT REPORT CARD")
print("==============================================")

print(f"  Student Name : {name}")
print(f"  Roll Number  : {roll_no}")

print("----------------------------------------------")

print(f"  Total Marks  : {total:.1f} / 500.0")
print(f"  Percentage   : {percentage:.2f}%")
print(f"  Result       : {result}")
print(f"  Grade        : {grade}")
print(f"  Remarks      : {remarks}")

print("==============================================")
