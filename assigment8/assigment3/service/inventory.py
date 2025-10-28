import numpy as np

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

    # def statistics(self):
    #     price = np.array([p.price for p in self.products])
    #     stock = np.array([p.stock for p in self.products])
    #     total_price_of_iteam = np.array([p.price*p.stock for p in self.products])

    #     avrage_price = np.average(price)
    #     max_price = np.max(price)

    #     print(f"avrage price :  {avrage_price:.2f}")
    #     # print(f"total price of every item : {np.mean(price):.2f}")
    #     print(f"maximum price {max_price}:.2f")

    #     print("total price of every item : ", total_price_of_iteam)
        
    def statistics(self):
        if not self.products:
            print("No products in inventory to analyze.")
            return
        
        prices = np.array([p.price for p in self.products])
        stocks = np.array([p.stock for p in self.products])
        total_values = np.array([p.price * p.stock for p in self.products])

        print("\n===== Inventory Statistics =====")
        print(f"Average product price: ₹{np.mean(prices):.2f}")
        print(f"Most expensive product price: ₹{np.max(prices):.2f}")
        print(f"Total count of all items in stock: {np.sum(stocks)}")
        print("\nTotal inventory value per product:")
        for p, val in zip(self.products, total_values):
            print(f" - {p.name}: ₹{val:.2f}")

        # Stats for specific tag
        tag = input("\nEnter a tag to view tag-specific stats (e.g., 'clearance'): ").lower().strip()
        tagged_products = [p for p in self.products if tag in p.tags]

        if not tagged_products:
            print(f"No products found with tag '{tag}'.")
        else:
            tag_prices = np.array([p.price for p in tagged_products])
            tag_values = np.array([p.price * p.stock for p in tagged_products])
            print(f"\n===== Stats for tag: '{tag}' =====")
            print(f"Average price: ₹{np.mean(tag_prices):.2f}")
            print(f"Total value: ₹{np.sum(tag_values):.2f}")
