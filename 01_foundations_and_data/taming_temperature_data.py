# You're a data analyst working on a weather project.
# You've collected a series of temperature readings in Celsius,
#  but your analysis tools and reports require temperatures in Fahrenheit.
# It's time to put your Python skills to work!
# You’ll create a program that efficiently converts a list of Celsius temperatures into their Fahrenheit equivalents,
# demonstrating the power of loops and variables in handling real-world data transformations.

celsius_temperatures = [0, 10, 25, 32, 100]
fahrenheit_temperatures = []

# Convert each Celsius temperature to Fahrenheit
for celsius in celsius_temperatures:  # Start the loop
    fahrenheit = (celsius * 9 / 5) + 32  # Celsius to Fahrenheit conversion formula
    fahrenheit_temperatures.append(fahrenheit)  # Append to the list

# Print the results (including the output from Step 1)
print("Celsius Temperatures:", celsius_temperatures)
print("Fahrenheit Temperatures:", fahrenheit_temperatures)
