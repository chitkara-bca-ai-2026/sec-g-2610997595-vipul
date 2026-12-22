
import os

# Create sample document if it does not exist
filename = "document.txt"

if not os.path.exists(filename):
    sample_text = """Artificial Intelligence is transforming modern industries.
Python provides powerful libraries for text processing and data analysis.
Developers use file handling to store and retrieve persistent records.
Modular programming ensures code is clean, reusable, and easy to maintain."""

    with open(filename, "w") as file:
        file.write(sample_text)


# Function to calculate document statistics
def get_document_statistics(filename):
    with open(filename, "r") as file:
        content = file.read()

    line_count = len(content.splitlines())
    word_count = len(content.split())
    char_count = len(content)

    return line_count, word_count, char_count


# Function to display document content
def display_document(filename):
    if not os.path.exists(filename):
        print("[ERROR] Document file not found.")
        return

    with open(filename, "r") as file:
        lines = file.readlines()

    print("\n--- Document Preview (document.txt) ---")

    for i, line in enumerate(lines, start=1):
        print(f"{i} | {line.rstrip()}")

    
# Main program
print("=" * 50)
print("       DOCUMENT STATISTICS ANALYZER")
print("=" * 50)

while True:
    print("\nSelect an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        lines, words, characters = get_document_statistics(filename)

        print("\n========== DOCUMENT REPORT ==========")
        print(f"Target File     : {filename}")
        print(f"Total Lines     : {lines}")
        print(f"Total Words     : {words}")
        print(f"Total Characters: {characters}")
        print("=" * 38)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("\nThank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("[ERROR] Invalid choice! Please enter 1, 2, or 3.")
