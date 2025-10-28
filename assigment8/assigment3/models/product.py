LOW_STOCK_LIMIT = 5

class Product:
    def __init__(self, name, stock, price, location, tags):
        self.name = name
        self.stock = stock
        self.price = price
        self.location = location
        self.tags = tags

    # Method to calculate total value of this product
    def value(self):
        return self.price * self.stock

    # Description of product
    def describe(self):
        return (f"name: {self.name}, stock: {self.stock}, price: {self.price}, "
                f"location: {self.location}, tags: {self.tags}")

    def __str__(self):
        return self.describe()

    def is_low_stock(self) -> bool:
        return self.stock < LOW_STOCK_LIMIT

    def apply_discount(self, discount: float):
        self.price *= (1 - discount / 100)


