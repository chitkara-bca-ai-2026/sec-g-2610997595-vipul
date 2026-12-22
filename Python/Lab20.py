
# Lab 20 - Daily Log Book

# Function to append a new entry
def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")

    print(f"[SUCCESS] New entry logged to '{filename}'.")


# Function to display complete log
def display_log(filename):
    with open(filename, "r") as file:
        entries = file.readlines()

    print("=" * 15, "DAILY LOG BOOK", "=" * 15)

    if len(entries) == 0:
        print("No log entries found.")
    else:
        for i, entry in enumerate(entries, start=1):
            print(f"[{i:02d}] {entry.strip()}")

        print(f"\nTotal Logged Entries: {len(entries)}")

    print("=" * 45)


# Main Program

filename = "daily_log.txt"

# Create file with sample entries if it does not exist
try:
    with open(filename, "x") as file:
        file.write("09:00 AM - System server startup verified.\n")
        file.write("10:30 AM - Morning attendance synchronized.\n")
        file.write("02:15 PM - Network security patch applied.\n")
except FileExistsError:
    pass


print("=" * 40)
print("          OFFICE DAILY LOG BOOK")
print("=" * 40)

while True:

    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == "2":
        display_log(filename)

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
