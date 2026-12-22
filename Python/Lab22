
import os

# Create sample report file
filename = "report.txt"

if not os.path.exists(filename):
    sample_text = """Annual Technology and AI Progress Report.
The adoption of Artificial Intelligence accelerated across business units.
AI algorithms improved diagnostic accuracy in healthcare operations.
Data engineering pipelines were upgraded to support real-time data streaming.
The company plans further investments in AI research and machine learning."""

    with open(filename, "w") as file:
        file.write(sample_text)


# Function to search keyword
def search_keyword(filename, keyword):
    count = 0

    print(f"\n--- Search Results for '{keyword}' ---")

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, start=1):

            if keyword.lower() in line.lower():
                occurrences = line.lower().count(keyword.lower())
                count += occurrences

                print(f"Line {line_number} ({occurrences} match): {line.strip()}")

    if count > 0:
        print(f"\n[FOUND] Total occurrences of '{keyword}': {count}")
    else:
        print(f"\n[NOT FOUND] Keyword '{keyword}' was not found.")

    return count


# Function to display complete document
def display_document(filename):
    print(f"\n--- Full Report Document ({filename}) ---")

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, start=1):
            print(f"{line_number} | {line.strip()}")


# Main program
print("=" * 40)
print("          KEYWORD SEARCH UTILITY")
print("=" * 40)

while True:

    print("\nSelect an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")

        if keyword.strip() == "":
            print("[ERROR] Keyword cannot be empty.")
        else:
            search_keyword(filename, keyword)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("\nThank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
