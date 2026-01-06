#10 int input from user and find their sum and average using List
a=[]
print("Enter 10 number")
for i in range(10):
    num=int(input("Enter number"+str(i+1)+':'))
    a.append(num)
print("Your 10 input numbers:",a)

sum=0
for i in a:
    sum+=i
print("The sum of givien 10 numbers:",sum)
avg=sum/10
print("The average of given 10 numbers is:",avg)
     
            
