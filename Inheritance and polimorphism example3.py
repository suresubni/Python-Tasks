#Inheritance and polimorphism example3
class vehicle():
    def start(self):
        print("Vehicle started")

class car(vehicle):
    def start(self):
        print("Car started")

v=vehicle()
v.start()
