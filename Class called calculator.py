#Class called calculator
class calculator:
    def __init__(self,a,b):
        self.num1=a
        self.num2=b
    def add(self):
        print("Addtion:",self.num1+self.num2)
    def sub(self):
        print("Subtraction:",self.num1-self.num2)
    def mul(self):
        print("Multiplication:",self.num1*self.num2)
    def div(self):
        print("Division:",self.num1/self.num2)
        
obj1=calculator(10,10)
obj1.add()
obj1.sub()
obj1.mul()
obj1.div()

        
