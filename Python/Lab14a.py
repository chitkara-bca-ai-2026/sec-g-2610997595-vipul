
# Lab 14 - Library Book Collection

# 1. Initial Data Setup
books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]

# Extract unique categories into a set
library_categories = set()

for title, author, year, category in books:
    library_categories.add(category)

# Student requested categories
student_wishlist = {
    "AI",
    "Cloud Computing",
    "Robotics",
    "Cybersecurity"
}

print("=" * 50)
print("       LIBRARY BOOK & CATEGORY MANAGER")
print("=" * 50)

# 2. Menu-driven system
while True:

    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    # Option 1: View Books
    if choice == "1":

        print("\n--- Current Library Catalog (Fixed Records) ---")

        for i, (title, author, year, category) in enumerate(books, 1):
            print(f'{i}. "{title}" by {author} ({year}) | Genre: {category}')

        print("Total Books:", len(books))

    # Option 2: Add New Book
    elif choice == "2":

        print("\n--- Add New Book Record ---")

        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ")
        category = input("Enter category/genre: ")

        # Create immutable tuple
        new_book = (title, author, year, category)

        books.append(new_book)

        # Update category set
        library_categories.add(category)

        print(f'\n[SUCCESS] "{title}" added as an immutable catalog record.')
        print(f'[INFO] Category set updated with: "{category}"')

    # Option 3: View Unique Categories
    elif choice == "3":

        print("\n--- Unique Categories Available in Library (Set) ---")

        for category in sorted(library_categories):
            print("-", category)

        print("Total Unique Genres:", len(library_categories))

    # Option 4: Add Category to Wishlist
    elif choice == "4":

        category = input("Enter category to add to wishlist: ")

        if category in student_wishlist:
            print(f'[INFO] "{category}" is already in the wishlist.')
        else:
            student_wishlist.add(category)
            print(f'[SUCCESS] "{category}" added to student wishlist.')

        print("\nUpdated Student Wishlist:")
        for item in sorted(student_wishlist):
            print("-", item)

    # Option 5: Category Gap Analysis
    elif choice == "5":

        print("\n" + "=" * 50)
        print("          CATEGORY GAP ANALYSIS")
        print("=" * 50)

        print("\nLibrary Categories:")
        print(library_categories)

        print("\nStudent Wishlist:")
        print(student_wishlist)

        # Intersection: Categories available in both
        common = library_categories.intersection(student_wishlist)

        # Difference: Categories requested but unavailable
        missing = student_wishlist.difference(library_categories)

        # Union: All unique categories
        all_categories = library_categories.union(student_wishlist)

        print("\n--- Intersection (Common Categories) ---")
        if common:
            for category in sorted(common):
                print("-", category)
        else:
            print("No common categories found.")

        print("\n--- Difference (Missing Categories) ---")
        if missing:
            for category in sorted(missing):
                print("-", category)
        else:
            print("No missing categories.")

        print("\n--- Union (All Categories) ---")
        for category in sorted(all_categories):
            print("-", category)

        print("\n--- Analysis Summary ---")
        print("Library Categories:", len(library_categories))
        print("Wishlist Categories:", len(student_wishlist))
        print("Common Categories:", len(common))
        print("Missing Categories:", len(missing))
        print("Total Unique Categories:", len(all_categories))

        print("\n" + "=" * 50)

    # Option 6: Exit
    elif choice == "6":

        print("\nThank you for using Library Book Manager!")
        print("Exiting program...")
        break

    # Invalid Choice
    else:
        print("[ERROR] Invalid choice! Please enter a number between 1 and 6.")
