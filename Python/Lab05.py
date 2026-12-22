```python
# Lab 05 - Engineering Calculation Tool

import math

# Display heading
print("========================================")
print("       ENGINEERING CALCULATION TOOL")
print("========================================")

# Taking input from the user
value = float(input("Enter a numerical value: "))
exponent = float(input("Enter an exponent: "))
decimal_value = float(input("Enter a decimal measurement: "))

# Calculations
power = math.pow(value, exponent)

square_root = math.sqrt(value)

ceil_value = math.ceil(decimal_value)

floor_value = math.floor(decimal_value)

# Display results
print("\n--- Results ---")

print(f"  Value              : {value}")
print(f"  Exponent           : {exponent}")
print(f"  Power (pow)        : {power}")
print(f"  Square Root (sqrt) : {square_root:.4f}")
print(f"  Decimal Value      : {decimal_value}")
print(f"  Ceil Value         : {ceil_value}")
print(f"  Floor Value        : {floor_value}")

print("========================================")
```