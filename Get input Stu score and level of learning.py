#Get input student score and level of learning using elif
a=int(input("Enter your mark out of 100:"))
if (a<35):
    print("Poor Student")
elif (a>=35 and a<70):
    print("Average Student")
elif (a>=70 and a<=100):
    print("Good Student")
else:
    print("Please enter valid marks")
