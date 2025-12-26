# parent class/base class

class Device:
    def __init__(self, brand , price):
        self.brand = brand
        self.price = price

    def info(self):
        return f"this is a {self.brand} brand and the device is priced {self.price}"


class Smartphone(Device): # inheritence
    def __init__(self, brand , price, camera):
        super().__init__(brand, price)
        self.camera = camera
    def details(self):
        return f"this is {self.brand} smartphone with a {self.camera}mp camera priced at {self.price}"

class ProSmartphone(Smartphone): # multilevel inheritence
    def __init__(self, brand , price, camera, style):
        super().__init__(brand, price, camera)
        self.style = style

    def pro_details(self):
        return (f"this is the {self.brand} prosmartphone with a {self.camera}mp camera priced at {self.price} "
                f"with style {self.style}")

# object for pro smartphone
pro = ProSmartphone("imax",50000,60,"promax")
print(pro.pro_details())
print(pro.info())
print(pro.details())



# object creation
#! iphone = Smartphone("apple", 40000, 50)
#! print(iphone.info())
#! print(iphone.details())