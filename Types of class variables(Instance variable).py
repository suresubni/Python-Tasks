#Types of class variables(Instance variable)
class phone:
    def __init__(self,brand,price,chargetype):
        self.brand=brand
        self.price=price
        self.chargetype=chargetype
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("ChargerType:",self.chargetype)
samsung=phone("Samsung","10000","Type-C")
samsung.display()
