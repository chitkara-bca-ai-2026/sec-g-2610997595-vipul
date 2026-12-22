
# Lab 19 - Student Notes Management System

import os

# Function to write notes into a file
def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)

    print(f"[SUCCESS] Notes successfully saved to '{filename}'.")


# Function to read notes from a file
def read_notes(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return file.read()
    else:
        return "No notes file exists yet."


# Main Program
print("=" * 40)
print("       STUDENT NOTES MANAGEMENT SYSTEM")
print("=" * 40)

filename = "notes.txt"

while True:
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        content = input("Enter notes to save: ")
        write_notes(filename, content)

    elif choice == "2":
        print(f"\n--- Notes Content ({filename}) ---")
        print(read_notes(filename))

    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
