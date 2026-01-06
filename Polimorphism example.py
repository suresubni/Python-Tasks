#Polimorphism example(Method overriding)
class Animal():
    def sound(self):
        print("Animam makes sound")

class dog(Animal):
    def sound(self):
        print("Dog barks")

class bird(Animal):
    def sound(self):
        print("Birds sing")

obj=dog()
obj.sound()
