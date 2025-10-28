# LOWSTOCK = 5
# print("hello")

# class Product:
#     def __init__(self, name, stock, price, location, tags):
#         self.name = name
#         self.stock = stock
#         self.price = price
#         self.location = location
#         self.tags = tags

#     def __str__(self):
#         return (f"name: {self.name}, stock: {self.stock}, price: {self.price}, "
#                 f"location: {self.location}, tags: {self.tags}")
    
#     def isLowStock(self):
#         return self.stock < LOWSTOCK
    
#     def giveDiscount(self, discount):
#         self.price *= 1 - discount / 100


# class Inventory:
#     def __init__(self):
#         self.products = []

#     def allProduct(self):
#         print("\nAll Products:")
#         for p in self.products:
#             print(p)

#     def stockWarning(self):
#         lowStockItems = [p for p in self.products if p.isLowStock()]
#         if not lowStockItems:
#             print("No low stock products.")
#             return
#         print("\nLow Stock Products:")
#         for p in lowStockItems:
#             print(p)
        
#     def addProduct(self, product):
#         self.products.append(product)
#         print("Product added successfully.")

#     def updateStock(self, name, newStock):
#         isFound = False
#         for p in self.products:
#             if p.name.lower() == name.lower():
#                 p.stock = newStock
#                 print(f"Stock updated for '{p.name}'.")
#                 isFound = True
#                 return
            
#         if not isFound:
#             print("------- Product not found --------")
    
#     def deleteProduct(self, name):
#         isFound = False
#         for p in self.products:
#             if p.name.lower() == name.lower():
#                 self.products.remove(p)
#                 isFound = True
#                 print(f"Product '{p.name}' deleted.")
#         if not isFound:
#             print("------- Product not found --------")

#     def totalInventoryValue(self):
#         return sum(p.price * p.stock for p in self.products)
    
#     def discount(self, tag, discount):
#         isFound = False
#         for p in self.products:
#             if tag in p.tags:
#                 oldPrice = p.price
#                 p.giveDiscount(discount)
#                 print(f"{p.name} old price: {oldPrice} → new price: {p.price}")
#                 isFound = True
#         if not isFound:
#             print("No products found with that tag.")
#         else:
#             print("Discount applied successfully. Check updated prices.")


# def main():
#     inventory = Inventory()
#     inventory.addProduct(Product("Rice", 10, 80, "shop-1", {"grocery"}))
#     inventory.addProduct(Product("Pasta", 3, 80, "shelf-2", {"grocery", "clearance"}))
#     inventory.addProduct(Product("Soap", 8, 30, "shelf-3", {"grocery"}))

#     while True:
#         print("\n===== Product Tracker Menu =====")
#         print("1. List all products")
#         print("2. Low stock warnings")
#         print("3. Add product")
#         print("4. Update stock")
#         print("5. Delete product")
#         print("6. Print total inventory value")
#         print("7. Apply discount by tag (e.g., 'clearance')")
#         print("8. Exit\n")

#         try:
#             choice = int(input("Enter your choice: "))
#         except ValueError:
#             print("-------- Please enter a valid number -------")
#             continue

#         if choice == 1:
#             inventory.allProduct()
#         elif choice == 2:
#             inventory.stockWarning()
#         elif choice == 3:
#             try:
#                 name = input("Enter the product name: ").strip()
#                 stock = int(input("Enter the product stock (number): "))
#                 price = int(input("Enter the product price (number): "))
#                 location = input("Enter the product location: ").lower().strip()
#                 tags = set(input("Enter tags (comma-separated): ").lower().split(","))
#                 p = Product(name, stock, price, location, tags)
#                 inventory.addProduct(p)
#             except ValueError:
#                 print("------ Invalid input. Try again. ---------")

#         elif choice == 4:
#             name = input("Enter the product name: ").strip()
#             try:
#                 newStock = int(input("Enter new stock quantity: "))
#                 inventory.updateStock(name, newStock)
#             except ValueError:
#                 print("---- Please enter a valid number -----")
#                 continue
        
#         elif choice == 5:
#             name = input("Enter the product name: ").strip()
#             inventory.deleteProduct(name)
        
#         elif choice == 6:
#             value = inventory.totalInventoryValue()
#             print("Total inventory value is:", value)
            
#         elif choice == 7:
#             try:
#                 tag = input("Enter tag to apply discount on: ").lower().strip()
#                 discount = int(input("Enter discount percentage: "))
#                 inventory.discount(tag, discount)
#             except ValueError:
#                 print("Please enter valid input.")
            
#         elif choice == 8:
#             print("Exiting program. Goodbye!")
#             break  
#         else:
#             print("------- Not a valid input -------")

#         input("\nPress Enter to continue...")

# main()












LOWSTOCK = 5
print("hello")

class Product:
    def __init__(self, name, stock, price, location, tags):
        self.name = name
        self.stock = stock
        self.price = price
        self.location = location
        self.tags = tags

    def __str__(self):
        return (f"name: {self.name}, stock: {self.stock}, price: {self.price}, "
                f"location: {self.location}, tags: {self.tags}")
    
    def is_low_stock(self):
        return self.stock < LOWSTOCK
    
    def give_discount(self, discount):
        self.price *= 1 - discount / 100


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


def main():
    inventory = Inventory()
    inventory.add_product(Product("Rice", 10, 80, "shop-1", {"grocery"}))
    inventory.add_product(Product("Pasta", 3, 80, "shelf-2", {"grocery", "clearance"}))
    inventory.add_product(Product("Soap", 8, 30, "shelf-3", {"grocery"}))

    while True:
        print("\n===== Product Tracker Menu =====")
        print("1. List all products")
        print("2. Low stock warnings")
        print("3. Add product")
        print("4. Update stock")
        print("5. Delete product")
        print("6. Print total inventory value")
        print("7. Apply discount by tag (e.g., 'clearance')")
        print("8. Exit\n")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("-------- Please enter a valid number -------")
            continue

        if choice == 1:
            inventory.all_products()
        elif choice == 2:
            inventory.stock_warning()
        elif choice == 3:
            try:
                name = input("Enter the product name: ").strip()
                stock = int(input("Enter the product stock (number): "))
                price = int(input("Enter the product price (number): "))
                location = input("Enter the product location: ").lower().strip()
                tags = set(input("Enter tags (comma-separated): ").lower().split(","))
                p = Product(name, stock, price, location, tags)
                inventory.add_product(p)
            except ValueError:
                print("------ Invalid input. Try again. ---------")

        elif choice == 4:
            name = input("Enter the product name: ").strip()
            try:
                new_stock = int(input("Enter new stock quantity: "))
                inventory.update_stock(name, new_stock)
            except ValueError:
                print("---- Please enter a valid number -----")
                continue
        
        elif choice == 5:
            name = input("Enter the product name: ").strip()
            inventory.delete_product(name)
        
        elif choice == 6:
            value = inventory.total_inventory_value()
            print("Total inventory value is:", value)
            
        elif choice == 7:
            try:
                tag = input("Enter tag to apply discount on: ").lower().strip()
                discount = int(input("Enter discount percentage: "))
                inventory.discount(tag, discount)
            except ValueError:
                print("Please enter valid input.")
            
        elif choice == 8:
            print("Exiting program. Goodbye!")
            break  
        else:
            print("------- Not a valid input -------")

        input("\nPress Enter to continue...")

main()
