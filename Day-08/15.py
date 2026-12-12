# Below 13 = Child, 13 to 19 = Teenager, and 20 or above = Adult.
# Test Case 1
# Input: Age: 15
# Output: Teenager
# Test Case 2
# Input: Age: 25
# Output: Adult


age = int(input("Enter your age "))
if age < 13:
    print("child")
elif age <= 19:
    print("Teenagar")
else:
    print("adult")