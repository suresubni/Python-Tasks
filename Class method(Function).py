#Class method(Function)
class laptop:
    chargerType="Type-C"

    def __init__(self):
        self.brand=""
        self.price=34

    def setprice(self,price):
        self.price=price

    def getprice(self):
        print(self.price)

    @classmethod
    def chargerType(cls):
        cls.chargerType="B-Type"
        print("Charger type changed to B")

    @staticmethod
    def info():
        print("This is laptop class")

hp=laptop()
hp.setprice(20000)
hp.getprice()
laptop.chargerType()
hp.info()

