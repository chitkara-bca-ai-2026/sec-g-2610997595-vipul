
# Lab 15 - Student Information Management System

# 1. Initial Student Records
students = {
    "101": {
        "Name": "Aman",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [85, 90, 78]
    },

    "102": {
        "Name": "Riya",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [92, 88, 95]
    },

    "103": {
        "Name": "Karan",
        "Branch": "BCA AI",
        "Semester": "1",
        "Marks": [74, 80, 82]
    }
}


# Function to display all students
def view_students():

    print("\n--- Enrolled Student Records ---")

    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():

        print(
            f"Roll No: {roll} | "
            f"Name: {details['Name']} | "
            f"Branch: {details['Branch']} | "
            f"Sem: {details['Semester']} | "
            f"Marks: {details['Marks']}"
        )

    print("Total Enrolled Students:", len(students))


# Function to search student
def search_student():

    roll = input("Enter Roll Number to search: ")

    student = students.get(roll)

    if student:

        print(f"\n[FOUND] Record for Roll No {roll}:")

        print("Name     :", student["Name"])
        print("Branch   :", student["Branch"])
        print("Semester :", student["Semester"])
        print("Marks    :", student["Marks"])

    else:
        print("[ERROR] Student record not found.")


# Function to register new student
def register_student():

    print("\n--- Register New Student ---")

    roll = input("Enter Roll Number: ")

    if roll in students:
        print("[ERROR] Roll Number already exists!")
        return

    name = input("Enter Student Name: ")
    branch = input("Enter Branch (e.g. BCA AI): ")
    semester = input("Enter Semester: ")

    marks = []

    print("Enter marks obtained in 3 subjects:")

    for i in range(1, 4):

        mark = int(input(f"  Subject {i}: "))

        if mark < 0 or mark > 100:
            print("[ERROR] Marks must be between 0 and 100.")
            return

        marks.append(mark)

    # Store student in nested dictionary
    students[roll] = {
        "Name": name,
        "Branch": branch,
        "Semester": semester,
        "Marks": marks
    }

    print(
        f"\n[SUCCESS] Student '{name}' "
        f"(Roll No: {roll}) registered successfully."
    )


# Function to update student details
def update_student():

    print("\n--- Update Student Details ---")

    roll = input("Enter Roll Number to update: ")

    student = students.get(roll)

    if student:

        print("1. Update Name")
        print("2. Update Branch")
        print("3. Update Semester")
        print("4. Update Marks")

        option = input("Enter update option (1-4): ")

        if option == "1":
            student["Name"] = input("Enter new name: ")

        elif option == "2":
            student["Branch"] = input("Enter new branch: ")

        elif option == "3":
            student["Semester"] = input("Enter new semester: ")

        elif option == "4":

            new_marks = []

            for i in range(1, 4):

                mark = int(input(f"Enter marks for Subject {i}: "))

                if mark < 0 or mark > 100:
                    print("[ERROR] Marks must be between 0 and 100.")
                    return

                new_marks.append(mark)

            student["Marks"] = new_marks

        else:
            print("[ERROR] Invalid update option.")
            return

        print("[SUCCESS] Student details updated successfully.")

    else:
        print("[ERROR] Student record not found.")


# Function to view academic performance
def academic_performance():

    print("\n--- Academic Performance ---")

    roll = input("Enter Roll Number: ")

    student = students.get(roll)

    if student:

        marks = student["Marks"]

        total = sum(marks)
        percentage = total / len(marks)

        if any(mark < 40 for mark in marks):
            result = "FAIL"
        else:
            result = "PASS"

        print("\n--- Academic Report ---")
        print("Student Name :", student["Name"])
        print("Roll Number  :", roll)
        print("Marks        :", marks)
        print("Total Marks  :", total, "/ 300")
        print(f"Percentage   : {percentage:.2f}%")
        print("Result       :", result)

    else:
        print("[ERROR] Student record not found.")


# Function to delete student
def delete_student():

    print("\n--- Delete Student Record ---")

    roll = input("Enter Roll Number to delete: ")

    student = students.pop(roll, None)

    if student:

        print(
            f"[SUCCESS] Student '{student['Name']}' "
            "record deleted successfully."
        )

    else:
        print("[ERROR] Student record not found.")


# 2. Main Menu
print("=" * 55)
print("       STUDENT INFORMATION MANAGEMENT SYSTEM")
print("=" * 55)

while True:

    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        view_students()

    elif choice == "2":
        search_student()

    elif choice == "3":
        register_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        academic_performance()

    elif choice == "6":
        delete_student()

    elif choice == "7":
        print("\nThank you for using Student Management System!")
        print("Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Enter a number between 1 and 7.")
