# print('''3. Remaining Money (Subtraction)
# Given the available money and the price of a bag, calculate the remaining money.
# Test Case 1
# Input:
# 500\n320


# Output:
# Remaining money = 180
# Test Case 2
# Input:
# 1000\n675

# Output:
# Remaining money = 325''')
# print()

avaiable_money = int(input("Enter your money "))
price_bag = int(input(" Enter your bag price" ))
remaining_money = avaiable_money - price_bag
print(remaining_money)