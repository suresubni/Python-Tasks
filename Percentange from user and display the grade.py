#Percentage from the user and display the grade
marks=int(input("Enter your marks:"))
if (marks>=90):
    print("Grade from your mark, Grade A")
elif (marks>=80 and marks<90):
    print("Grade B")
elif (marks>=60 and marks<80):
    print("Grade C")
elif (marks<60 and marks>=35):
    print("Grade D")
else:
    print("You should study hard")
