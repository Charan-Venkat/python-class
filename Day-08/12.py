# # 
# If a person's travel budget is ₹150 or more, suggest a cab; otherwise,
#  suggest a bus.
# Test Case 1
# Input: Budget: 250
# Output: Travel by cab
# Test Case 2
# Input: Budget: 60
# Output: Travel by bus


travel = int(input("Enter your budget"))
if travel >=150:
    print(" suggest cab") 
else: 
    print("sugest bus ")