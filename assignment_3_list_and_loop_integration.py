celcius = []
print("Enter 5 temperature in Celsius")

for t in range(5):
    while True:
        try:
            temps = int(input(f"Temperature {t+1}:"))
            celcius.append(temps)
            break
        except ValueError:
            print("Please enter numbers only")
print("=== Temperature Analysis ===")
print(f"Celsius temperatures: {celcius}")

fahrenheit = []

for c in celcius:
    f = (c*9/5) + 32
    fahrenheit.append(f)
print(f"Fahrenheit temperatures: {fahrenheit}")

# Find the highest and lowest temperatures
# Count how many temperatures are above 20°C
# Show all original temperatures
# Show converted temperatures
# Show statistics (high, low, count above 20°C)