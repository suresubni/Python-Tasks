#Making mini calculator using elif
a=int(input("Enter A value:"))
b=int(input("Enter B value:"))
operator=input("Would you like to add/sub/mul/div:")
if (operator=="add"):
    print("Your adding value is:",a+b)
elif (operator==sub):
    print("Your subtract value is:",a-b)
elif (operator==mul):
    print("Your multiply value is:",a*b)
elif (operator==div):
    print("Your division value is:",a/b)
else:
    print("Please enter valid operator")

