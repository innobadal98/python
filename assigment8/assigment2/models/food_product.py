from models.product import Product
class FoodProduct(Product):
    def __init__(self, name, stock, price, location, tags, expiry_date:str):
        super().__init__(name, stock, price, location, tags)
        self.expiry_date = expiry_date
    
    def describe(self):
        product_describe = super().describe()
        return f"{product_describe} expire date : {self.expiry_date}"
