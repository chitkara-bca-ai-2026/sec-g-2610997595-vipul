# Lab 13 - Inventory Control System

# Initialize inventory list
inventory = ["Notebook", "Pen", "Eraser", "Ruler"]

# Display heading
print("========================================")
print("        INVENTORY CONTROL SYSTEM")
print("========================================")

# Menu-driven program
while True:

    print("\nSelect an operation:")
    print("1. View Inventory")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Sort Inventory")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    # 1. View Inventory
    if choice == "1":

        print("\n--- Current Inventory ---")

        if len(inventory) == 0:
            print("Inventory is empty.")
        else:
            for i, item in enumerate(inventory, start=1):
                print(f"{i}. {item}")

    # 2. Add Item
    elif choice == "2":

        item = input("Enter item name to add: ")

        if item.strip() == "":
            print("[ERROR] Item name cannot be empty.")
        elif item in inventory:
            print(f"[ERROR] '{item}' already exists in inventory.")
        else:
            inventory.append(item)
            print(f'[SUCCESS] "{item}" added to inventory.')

    # 3. Remove Item
    elif choice == "3":

        item = input("Enter item name to remove: ")

        if item in inventory:
            inventory.remove(item)
            print(f'[SUCCESS] "{item}" removed from inventory.')
        else:
            print(f'[ERROR] "{item}" not found in inventory.')

    # 4. Sort Inventory
    elif choice == "4":

        inventory.sort()

        print("\n[SUCCESS] Inventory sorted alphabetically.")
        print("Updated Inventory:")

        for i, item in enumerate(inventory, start=1):
            print(f"{i}. {item}")

    # 5. Exit
    elif choice == "5":

        print("\nThank you for using Inventory Control System!")
        print("Exiting program...")
        break

    # Invalid choice
    else:
        print("[ERROR] Invalid choice! Please enter a number between 1 and 5.")
