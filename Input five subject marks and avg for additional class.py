#Input five marks and avg for additional class
Tamil=int(input("Enter your Tamil mark:"))
english=int(input("Enter your English mark:"))
maths=int(input("Enter your Maths mark:"))
science=int(input("Enter your Science mark:"))
social_science=int(input("Enter your Social Science mark:"))
add=(Tamil+english+maths+science+social_science)
print("Five subject adding value is:",add)
avg=(add/5)
print("Your score Average is:",avg)
if (avg<=35):
    print("Additional class is required")
else:
    print("You are good to go")




