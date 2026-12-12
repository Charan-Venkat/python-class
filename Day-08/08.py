# # 
# Read two numbers and display the greater one. If they are equal, display Both numbers are equal.
# Test Case 1
# Input: First: 45, Second: 28
# Output: 45 is greater
# Test Case 2
# Input: First: 30, Second: 30
# Output: Both numbers are equal


a = int(input("Enter first number "))
b = int(input("Enter second number "))
if a > b:
    print(a, "is greater ")
elif b > a:
    print(b,"is greater ")
else:
    print("Both numbers are equal")