
# . Choose Food Based on Wallet Amount
# A boy goes to a hotel. If his wallet amount is greater than or equal to the biryani price, he buys biryani; otherwise, he buys tiffin.
# Test Case 1
# Input: Wallet: 250, Biryani price: 180
# Output: You can eat biryani
# Test Case 2
# Input: Wallet: 80, Biryani price: 180
# Output: You can eat tiffin


wallet = int(input("enter your wallet amount"))
biryani_price = int(input("enter your biryani"))
if wallet >= biryani_price:
  print("you can eat biryani")
else:
    ("you can eat tiffin")