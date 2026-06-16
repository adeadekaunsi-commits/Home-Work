# Exercise 3: The Smart home thermostat
# Step 1: Get user input for the current temperature
current_temp = float(input("Enter the current temperature in Celsius: "))

# Step 2: Check the temperature range and activate the correct system
if current_temp < 18:
    print("heater is ON")
elif current_temp >= 18 and current_temp <= 25:
    print("Eco-Ventilation system is ON")
else:
    print("Air conditioning is ON")