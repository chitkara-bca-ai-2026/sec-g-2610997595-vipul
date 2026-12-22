
# Lab 14 - Library Book Collection

# 1. Initial Data Setup
books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]

# Create library category set
library_categories = set()

for title, author, year, category in books:
    library_categories.add(category)

# Student wishlist
student_wishlist = {
    "AI",
    "Cloud Computing",
    "Robotics",
    "Cybersecurity"
}

# Heading
print("=" * 55)
print("          LIBRARY BOOK & CATEGORY MANAGER")
print("=" * 55)

# 2. Menu-driven program
while True:

    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    # Choice 1: View Books
    if choice == "1":

        print("\n--- Current Library Catalog (Fixed Records) ---")

        for i, book in enumerate(books, 1):

            title, author, year, category = book

            print(f'{i}. "{title}" by {author} ({year}) | Genre: {category}')

        print("Total Books:", len(books))

    # Choice 2: Add New Book
    elif choice == "2":

        print("\n--- Add New Book Record ---")

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")
        category = input("Enter category/genre: ")

        # Store book as immutable tuple
        new_book = (title, author, year, category)

        books.append(new_book)

        # Update library categories
        library_categories.add(category)

        print(f'\n[SUCCESS] "{title}" added as an immutable catalog record.')
        print(f'[INFO] Category set updated with: "{category}"')

    # Choice 3: View Categories
    elif choice == "3":

        print("\n--- Unique Categories Available in Library (Set) ---")

        for category in sorted(library_categories):
            print("-", category)

        print("Total Unique Genres:", len(library_categories))

    # Choice 4: Add to Wishlist
    elif choice == "4":

        print("\n--- Add to Student Wishlist ---")

        category = input("Enter requested category: ")

        student_wishlist.add(category)

        print(f'[SUCCESS] "{category}" added to student wishlist.')

    # Choice 5: Category Gap Analysis
    elif choice == "5":

        print("\n" + "=" * 15 + " CATEGORY GAP ANALYSIS " + "=" * 15)

        print("Library Holdings (Set):", sorted(library_categories))
        print("Student Wishlist (Set):", sorted(student_wishlist))

        print("-" * 60)

        # Intersection
        common = library_categories & student_wishlist

        # Difference
        missing = student_wishlist - library_categories

        # Union
        combined = library_categories | student_wishlist

        print("\n1. Already in Stock (Intersection &):")
        print("  ", sorted(common))

        print("\n2. Purchase Order Needed (Difference -):")
        print("  ", sorted(missing))

        print("\n3. Full Combined Genre Coverage (Union |):")
        print("  ", sorted(combined))

        print("=" * 60)

    # Choice 6: Exit
    elif choice == "6":

        print("\nThank you for using the Library Manager. Goodbye!")
        break

    # Invalid choice
    else:

        print("[ERROR] Invalid choice! Please enter a number from 1 to 6.")
