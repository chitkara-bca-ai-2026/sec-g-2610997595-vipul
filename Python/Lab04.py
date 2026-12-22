# Lab 04 - Data Conversion Utility

# Taking input from the user
print("================================================")
print("             DATA CONVERSION UTILITY")
print("================================================")

product_name = input("Enter Product Name : ")
price = float(input("Enter Price        : "))
quantity = int(input("Enter Quantity     : "))

# Calculate total price
total_price = price * quantity

# Convert total amount into string
amount_str = str(total_price)

# Display type casting summary
print("\n------------------------------------------------")
print("             TYPE CASTING SUMMARY")
print("------------------------------------------------")

print(f"{'Variable':<18} {'Value':<18} {'Python Type'}")
print("------------------------------------------------")

print(f"{'product_name':<18} {product_name:<18} {type(product_name)}")
print(f"{'price':<18} {price:<18} {type(price)}")
print(f"{'quantity':<18} {quantity:<18} {type(quantity)}")
print(f"{'total_price':<18} {total_price:<18} {type(total_price)}")
print(f"{'amount_str':<18} {amount_str:<18} {type(amount_str)}")

print("------------------------------------------------")

# Display invoice
print("\n------------------------------------------------")
print("                  TAX INVOICE")
print("------------------------------------------------")

print(f"  Product Name    : {product_name}")
print(f"  Price per Unit  : Rs. {price:.2f}")
print(f"  Quantity        : {quantity}")
print("  --------------------------------------------")
print(f"  Invoice Total   : Rs. {amount_str}")

print("================================================")