# If the temperature is 35°C or above, display Hot weather; otherwise, display Normal weather.
# Test Case 1
# Input: Temperature: 39
# Output: Hot weather
# Test Case 2
# Input: Temperature: 28
# Output: Normal weather


temperature = int(input("Enter your temperature"))
if temperature >=35:
    print("whether is so hot")
else:
    print("whether is normal")