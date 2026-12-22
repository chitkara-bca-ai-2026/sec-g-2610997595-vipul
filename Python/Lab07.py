# Lab 07 - Calendar Verification System

# Display heading
print("========================================")
print("       CALENDAR VERIFICATION SYSTEM")
print("========================================")

# Taking input from the user
year = int(input("Enter year: "))

# Validate input
if year <= 0:
    print("Error: Please enter a positive year.")

else:
    # Check leap year
    if year % 400 == 0:
        status = "LEAP YEAR"
        reason = "Century year divisible by 400"
        days = 366
        feb_days = 29

    elif year % 100 == 0:
        status = "COMMON YEAR"
        reason = "Century year not divisible by 400"
        days = 365
        feb_days = 28

    elif year % 4 == 0:
        status = "LEAP YEAR"
        reason = "Divisible by 4 and not a century year"
        days = 366
        feb_days = 29

    else:
        status = "COMMON YEAR"
        reason = "Not divisible by 4"
        days = 365
        feb_days = 28

    # Display results
    print("\n----------------------------------------")
    print("Year:", year)
    print("Status:", status)
    print("Days in Year:", days, "days")
    print("Days in February:", feb_days, "days")
    print("Reason:", reason)
    print("----------------------------------------")
