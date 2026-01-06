#Count even and odd numbers between 1 to 10
E_count=0
O_count=0
for i in range(1,11):
    if (i%2==0):
        E_count+=1
    else:
        O_count+=1
print("count of even numbers between 1 to 10:",E_count)
print("count of odd numbers between 1 to 10:",O_count)
        
