#Error handling
try:
    a=int(input('a:'))
    b=int(input('b:'))
    c=(input('c:'))
    print(d)

except ValueError as e:
    print("Something went wrong",e)
except TypeError as e:
    print("TypeError ",e)
finally:
    print("done")
