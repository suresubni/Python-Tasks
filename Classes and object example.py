#Classes and object example
class goa:
    name=""
    foodie=""
    def party(self):
        print("Lets party....")
    def beach(self):
        print("Enjoying the beach....")

Suresh=goa()
Divya=goa()

Suresh.name="Suresh"
Divya.name="Divya"
Suresh.foodie="no"
Divya.foodie="yes"
print(Suresh.name)
print("foodie:",Suresh.foodie)
Suresh.party()
print(Divya.name)
print("foodie:",Divya.foodie)
Divya.beach()

