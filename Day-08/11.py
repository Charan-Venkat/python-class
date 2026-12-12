# A shop gives a discount when the bill is ₹1000 or more
# . Display whether the customer gets a discount.
# Test Case 1
# Input: Bill: 1500
# Output: Discount applicable

discount = (int(input("Enter your bill")))
if discount >= 1000:
  print("get discount")
else:
  print(" no discount")