#Inheritance and polimorphism example3
class employee():
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
class manager(employee):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department=department
    def display(self):
        print(self.name,self.salary,self.department)
m1=manager("Suresh","50000","Computer Engineering")
m1.display()
