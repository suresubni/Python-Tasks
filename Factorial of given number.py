#Factorial of given number using while loop
print("Factorial of givn number")
a=int(input("Enter any number:"))
i=a
fact=1
while (i>0):
    fact=fact*i
    i=i-1
print(fact)
print(type(a))
