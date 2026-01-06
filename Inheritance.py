# single Inhertance
print("single inheritance")
class dad():
    def phone(self):
        print("Dad's phone")
class son(dad):
    def laptop(self):
        print("Son's laptop")

suresh=son()
suresh.phone()

#Multiple inheritance
print("multiple inheritance")
class dad():
    def phone(self):
        print("Dad's phone")
class mom():
    def sweet(self):
        print("Mom's phone")
        
class son(dad,mom):
    def laptop(self):
        print("Son's laptop")

suresh=son()
suresh.phone()
suresh.sweet()


#Multiple-level inheritance
print("multi-level inheritance")

class grandpa():
    def phone(self):
        print("Grandpas's phone")
class dad(grandpa):
    def money(self):
        print("Dad's money")
class son(dad):
    def laptop(self):
        print("Son's laptop")
suresh=son()
suresh.laptop()
suresh.money()

d=dad()
d.phone()

