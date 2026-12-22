
import csv
import os

# Create CSV file with sample records if it doesn't exist
filename = "students_data.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["RollNo", "Name", "Subject", "Marks"])
        writer.writerows([
            [101, "Aman", "Python", 85],
            [102, "Riya", "Python", 92],
            [103, "Karan", "Python", 45],
            [104, "Neha", "Python", 78],
            [105, "Rohit", "Python", 38],
            [106, "Pooja", "Python", 62]
        ])


# Function to display all students
def read_all_students(filename):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        print("\n========== ALL ENROLLED STUDENTS ==========")
        print("Roll No   Name       Subject      Marks")
        print("------------------------------------------")

        count = 0
        for row in reader:
            print(f"{row['RollNo']:<10}{row['Name']:<11}"
                  f"{row['Subject']:<13}{row['Marks']}")
            count += 1

        print("------------------------------------------")
        print("Total Records:", count)


# Function to filter students above threshold
def filter_students_above_threshold(filename, threshold=50):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        print("\n========== STUDENTS WITH MARKS > 50 ==========")
        print("Roll No   Name       Subject      Marks")
        print("----------------------------------------------")

        count = 0

        for row in reader:
            if int(row["Marks"]) > threshold:
                print(f"{row['RollNo']:<10}{row['Name']:<11}"
                      f"{row['Subject']:<13}{row['Marks']}")
                count += 1

        print("----------------------------------------------")
        print("Qualified Students Count:", count)


# Main program
while True:
    print("\n========== STUDENT RESULT ANALYSIS SYSTEM ==========")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        read_all_students(filename)

    elif choice == "2":
        filter_students_above_threshold(filename, 50)

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
