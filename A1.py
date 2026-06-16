# 1: The automated Cashier (Billing Calculator)
# Step 1: Get user input and convert to correct data types
price = float(input("Enter the price of the coffee: "))
quantity = int(input("Enter the quantity of coffee: "))

# Step 2: calculate the initial total
initial_total = price * quantity

# Step 3: Apply discount if total is over $20
if initial_total > 20:
    final_total = initial_total - 5
else:
    final_total = initial_total

# Step 4: Display the final amount
print("Your final bill is: $", final_total)