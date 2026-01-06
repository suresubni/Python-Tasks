#Input range from a and b def(Function)
def printrange():
    print("Range from your given two inputs:")
    a=int(input("Enter A:"))
    b=int(input("Enter B:"))
    
    for i in range(a+1,b):
        print(i)
    else:
        print("There is number between from your given input")
printrange()
