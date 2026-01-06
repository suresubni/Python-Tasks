#Encapsulation
class company():
    def __init__(self):
        self.__companyName="Youtube"
    def companyName(self):
        print(self.__companyName)

c1=company()
print(c1.__companyName)
