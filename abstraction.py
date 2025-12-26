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

    def _brew(self):
        # Steps involved in brewing the coffee
        return f" Brewing a {self.size} {self.drink_type} for {self.customer_name}"

    def make_coffee(self):
        print(f" Order placed by {self.customer_name}")
        return self._brew()

# create an object as order
order = CoffeeOrder("keerthi","Latte","small")

# use abstraction to make coffee
print(order.make_coffee())
