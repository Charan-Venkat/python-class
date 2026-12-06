# 5. Free Delivery
# An online store gives free delivery for orders of ₹500 or more. Display whether delivery is free or charged.
# Test Case 1
# Input: Order amount: 650
# Output: Free delivery
# Test Case 2
# Input: Order amount: 320
# Output: Delivery charges apply


order= int(input("Enter your order amount:"))

if order>= 500:
   print(" you get free delivery")
else:
  print(" you don't get free delivery")