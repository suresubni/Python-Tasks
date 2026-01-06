#Function called add return add and mul def(Function)
print("(a+b)*c")
a=int(input("Enter A value:"))
b=int(input("Enter B value:"))
c=int(input("Enter C value:"))
def add(a,b):
    return a+b
added=add(a,b)
print("Added value is:",added)
multiply=added*c
print("The value of given sum (a+b)*c:",multiply)
