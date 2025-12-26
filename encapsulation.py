class CoffeeOrder:
    def __init__(self, customer_name, drink_type, size):
        self.customer_name = customer_name
        self.drink_type = drink_type
        self.size = size
        self._price = 500

    # public method to display the order summary
    def get_order_summary(self):
        return f"{self.customer_name} ordered a {self.size} sized {self.drink_type}"

    # Private method to calculate the price
    def __calculate_price(self):
        return f"Total : {self._price}"

    # Public methodto safely access the price
    def get_price(self):
        return self.__calculate_price()

order = CoffeeOrder("Keerthi", "Latte", "Large")

#Access public attributes
print(order.customer_name)
print(order.get_order_summary())

print(order.get_price())