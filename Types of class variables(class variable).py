#Types of class variables(class variable)
class phone:
    chargertype="Type-C"
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
        
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("ChargerType:",self.chargertype)
samsung=phone("Samsung","10000")

samsung.display()
