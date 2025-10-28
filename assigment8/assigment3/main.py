from models.product import Product
from models.food_product import FoodProduct
from service.inventory import Inventory

def main():
    inventory = Inventory()
    inventory.add_product(Product("Rice", 15, 100, "shop-1", {"grocery"}))
    inventory.add_product(Product("Pasta", 8, 20, "shelf-2", {"grocery", "clearance"}))
    inventory.add_product(Product("Soap", 12, 50, "shelf-3", {"grocery"}))

    while True:
        print("----------- assigment 2 ----------")
        print("\n===== Product Tracker Menu =====")
        print("1. List all products")
        print("2. Low stock warnings")
        print("3. Add product")
        print("4. Update stock")
        print("5. Delete product")
        print("6. Print total inventory value")
        print("7. Apply discount by tag (e.g., 'clearance')")
        print("8. Exit \n")

        print("9. Show Statistics Report\n")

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
                is_food_product = bool(input("is it a food product (y/n)"))
                print(is_food_product)
                if is_food_product:
                    expiry_date = input("give expiry of food product")
                    p = FoodProduct(name, stock, price, location, tags,expiry_date)
                else: p = Product(name, stock, price, location, tags)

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
        elif choice == 9:
            inventory.statistics()
        else:
            print("------- Not a valid input -------")

        input("\nPress Enter to continue...")

main()