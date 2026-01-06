#Real time example for class
class laptop:
    price=""
    processor=""
    ram=""

hp=laptop()
dell=laptop()
lenovo=laptop()

hp.price=50000
hp.processor="i5"
hp.ram="16gb"

dell.price=40000
dell.processor="i7"
dell.ram="8gb"

lenovo.price=15000
lenovo.processor="i3"
lenovo.ram="4gb"

print(hp.price,hp.processor,hp.ram)

