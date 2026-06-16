# Exercise 2: Access granted (Simple Login Verification)

# Step 1: Set the correct login details
correct_username = "admin"
correct_pin = "1234"

# Step 2: Get user input for username and pin
username = input("Enter your username: ")
pin = input("Enter your pin: ")

# Step 3: check if BOTH the username and pin are correct
if username == correct_username and pin == correct_pin:
    print("Access granted")
else:
    print("Access denied")