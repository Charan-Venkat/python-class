# For marks out of 100: 90 and above = A, 75–89 = B, 50–74 = C, below 50 = D.
# Test Case 1
# Input: Marks: 92
# Output: Grade A
# Test Case 2
# Input: Marks: 68
# Output: Grade C


marks = int(input("Enter your marks"))
if marks >= 90 and marks <100:
    print("Agrade")
elif marks >= 75 and marks <89:
    print("Bgrade")
elif marks >= 50 and marks < 74:
    print("C grade")
elif marks <= 50:
    print("D grade")
else:
    print("undefined")