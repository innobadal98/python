
class Inventory:
    def __init__(self):
        self.products = []

    def all_products(self):
        print("\nAll Products:")
        for p in self.products:
            print(p)

    def stock_warning(self):
        low_stock_items = [p for p in self.products if p.is_low_stock()]
        if not low_stock_items:
            print("No low stock products.")
            return
        print("\nLow Stock Products:")
        for p in low_stock_items:
            print(p)
        
    def add_product(self, product):
        self.products.append(product)
        print("Product added successfully.")

    def update_stock(self, name, new_stock):
        is_found = False
        for p in self.products:
            if p.name.lower() == name.lower():
                p.stock = new_stock
                print(f"Stock updated for '{p.name}'.")
                is_found = True
                return
            
        if not is_found:
            print("------- Product not found --------")
    
    def delete_product(self, name):
        is_found = False
        for p in self.products:
            if p.name.lower() == name.lower():
                self.products.remove(p)
                is_found = True
                print(f"Product '{p.name}' deleted.")
        if not is_found:
            print("------- Product not found --------")

    def total_inventory_value(self):
        return sum(p.price * p.stock for p in self.products)
    
    def discount(self, tag, discount):
        is_found = False
        for p in self.products:
            if tag in p.tags:
                old_price = p.price
                p.give_discount(discount)
                print(f"{p.name} old price: {old_price} → new price: {p.price}")
                is_found = True
        if not is_found:
            print("No products found with that tag.")
        else:
            print("Discount applied successfully. Check updated prices.")

