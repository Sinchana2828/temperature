temperature = float(input("Enter temperature in °C: "))

# Determine status
if temperature <= 30:
    status = "Normal"
else:
    status = "Hot"

# Display result
print(f"Temperature: {temperature}°C")
print(f"Status: {status}")

temperature = float(input("Enter temperature in °C: "))


if temperature <= 30:
    status = "Normal"
else:
    status = "Hot"


fahrenheit = (temperature * 9/5) + 32


print(f"Temperature: {temperature}°C")
print(f"Status: {status}")
print(f"Temperature in Fahrenheit: {fahrenheit}°F")