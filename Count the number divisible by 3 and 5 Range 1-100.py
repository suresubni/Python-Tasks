#Count the number which is divisible by 3 and 5 Range 1-100
count=0
for i in range(1,101):
    if (i%3==0 and i%5==0):
        count+=1
print("Tot count of number which is divisible by 3 and 5 range 1-100:",count)
