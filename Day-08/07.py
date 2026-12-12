#  ATM Withdrawal
# If the withdrawal amount is less than or equal to the account balance, display Withdrawal successful; otherwise, display Insufficient balance.
# Test Case 1
# Input: Balance: 5000, Withdrawal: 2000
# Output: Withdrawal successful
# Test Case 2
# Input: Balance: 1500, Withdrawal: 2000
# Output: Insufficient balanc

balance = 5000
amount = int(input("Enter your amount:"))

if amount <= balance:
    print("withdral sucessfull")
    
else:
    print("Insufficient balance")
