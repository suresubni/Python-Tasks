#Salary and age for getting loan eligible using nested if
name=input("Enter your name:")
salary=int(input("Enter your monthly salary:"))
age=int(input("Enter your age:"))
if (salary>=20000 or age<=25):
    loan_amount=int(input("Please Enter your Required Loan Amount:"))
    if (loan_amount<=50000):
        print("You are eligible for loan amount")
    else:
        print("Sorry the maximum loan amount is only less than or equal to 50,000")
    
  
