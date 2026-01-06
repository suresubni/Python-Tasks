#Class teacher details
class teacher:
    def __init__(self,name,reg):
        self.name=name
        self.regno=reg
        
    def display(self):
        
        print("Name:",self.name)
        print("Register No:",self.regno)

t1=teacher("Suresh","73801474")

t2=teacher("Divya","14747380")

t1.display()
t2.display()



        
