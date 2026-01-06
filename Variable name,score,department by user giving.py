#Variable name,score,department by user giving
name=input("Enter your name:")
score=int(input("Enter your score:"))
deparment=input("Enetr your Deparment:")

if score <=100:
    divide=score/10
    print("Your score dividing by 10:",divide)
else:
    print("please enter your score only out of 100")
print("My name is:",name)
print("My score is:",divide)
print("My department is:",deparment)
    
