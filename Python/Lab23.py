
import os

filename = "student_marks.txt"


# Create sample file if it does not exist
if not os.path.exists(filename):
    with open(filename, "w") as file:
        file.write("Aman,85\n")
        file.write("Riya,92\n")
        file.write("Karan,78\n")


# Function to store student details
def store_student(filename, name, marks):
    with open(filename, "a") as file:
        file.write(f"{name},{marks}\n")

    print(f"[SUCCESS] Record for '{name}' ({marks} marks) stored successfully.")


# Function to display records and calculate average
def display_and_calculate_average(filename):

    if not os.path.exists(filename):
        print("[ERROR] Student marks file not found.")
        return

    students = []
    marks_list = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line:
                name, marks = line.split(",")
                marks = int(marks)

                students.append((name, marks))
                marks_list.append(marks)

    if len(marks_list) == 0:
        print("No student records available.")
        return

    total_marks = sum(marks_list)
    average = total_marks / len(marks_list)

    print("\n========== STUDENT MARKS LEDGER ==========")
    print("No.  Student Name          Marks Obtained")
    print("------------------------------------------")

    for i, (name, marks) in enumerate(students, start=1):
        print(f"{i:<4} {name:<22} {marks}")

    print("------------------------------------------")
    print(f"Total Students : {len(students)}")
    print(f"Total Marks    : {total_marks}")
    print(f"Class Average  : {average:.2f}")
    print("==========================================")


# Main program
print("=" * 42)
print("       STUDENT MARKS FILE HANDLING TOOL")
print("=" * 42)

while True:

    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        display_and_calculate_average(filename)

    elif choice == "2":
        name = input("Enter Student Name: ").strip()

        if not name or "," in name:
            print("[ERROR] Please enter a valid student name.")
            continue

        try:
            marks = int(input("Enter Marks (0-100): "))

            if 0 <= marks <= 100:
                store_student(filename, name, marks)
            else:
                print("[ERROR] Marks must be between 0 and 100.")

        except ValueError:
            print("[ERROR] Please enter valid integer marks.")

    elif choice == "3":
        print("\nThank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
