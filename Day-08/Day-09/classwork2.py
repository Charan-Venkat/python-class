number1 = int(input("Enter your number"))
number2 = int(input(" Enter your number "))
number3 = int (input("Enter your number "))

if number1 > number3:
    print (number1,"is minimum")
elif number2 > number3:
    print (number2, "is minimum")
elif number3 > number1:
    print(number3,"is"  "minimum")
else: 
    print("there are equal")
