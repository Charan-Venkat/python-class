#     After distributing chocolates equally, find how many chocolates remain.
# Test Case 1
# Input:

# 24\n5

# Output:
# Remaining chocolates = 4

# Test Case 2
# Input:
# 50\n8

# Output:
# Remaining chocolates = 2  ''')
# print()

students_no =  int(input("Enter how many students "))
chocalates_distribute =  int(input("Enter your chocaltes "))
remaining = students_no % chocalates_distribute
print (remaining)


