
# Lab 16 - Utility Calculator

# Function Definitions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def modulus(a, b):
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    return base ** exp


def format_number(n):
    if n == int(n):
        return int(n)
    else:
        return n


# Session History
history = []


# Main Program
while True:

    print("\n==========================================")
    print("       ENTERPRISE MODULAR UTILITY CALCULATOR")
    print("==========================================")

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    # Choice 1: Addition
    if choice == "1":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = add(a, b)

        record = f"{format_number(a)} + {format_number(b)} = {format_number(result)}"
        history.append(record)

        print("[RESULT]", record)

    # Choice 2: Subtraction
    elif choice == "2":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = subtract(a, b)

        record = f"{format_number(a)} - {format_number(b)} = {format_number(result)}"
        history.append(record)

        print("[RESULT]", record)

    # Choice 3: Multiplication
    elif choice == "3":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = multiply(a, b)

        record = f"{format_number(a)} * {format_number(b)} = {format_number(result)}"
        history.append(record)

        print("[RESULT]", record)

    # Choice 4: Division
    elif choice == "4":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = divide(a, b)

        if result is None:
            print("[ERROR] Division by zero is not allowed.")

        else:
            record = f"{format_number(a)} / {format_number(b)} = {format_number(result)}"
            history.append(record)

            print("[RESULT]", record)

    # Choice 5: Modulus
    elif choice == "5":

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = modulus(a, b)

        if result is None:
            print("[ERROR] Modulus by zero is not allowed.")

        else:
            record = f"{format_number(a)} % {format_number(b)} = {format_number(result)}"
            history.append(record)

            print("[RESULT]", record)

    # Choice 6: Power
    elif choice == "6":

        base = float(input("Enter base number: "))

        exponent = input(
            "Enter exponent (Press Enter for default square): "
        )

        if exponent == "":
            result = power(base)
            exp = 2
        else:
            exp = float(exponent)
            result = power(base, exp)

        record = f"{format_number(base)} ** {format_number(exp)} = {format_number(result)}"
        history.append(record)

        print("[RESULT]", record)

    # Choice 7: Calculation History
    elif choice == "7":

        print("\n========== CALCULATION HISTORY ==========")

        if len(history) == 0:
            print("No calculations performed yet.")

        else:
            for i, calculation in enumerate(history, start=1):
                print(f"{i}. {calculation}")

        print("=========================================")

    # Choice 8: Exit
    elif choice == "8":

        print("\nThank you for using Utility Calculator!")
        print("Goodbye!")
        break

    # Invalid Choice
    else:

        print("[ERROR] Invalid choice! Please enter a number from 1 to 8.")
