import re
from products_module import *
from user_module import *




class Shop:
    def __init__(self, name, shop_id):
        self.name = name
        self.shop_id = shop_id
        # Products in Supermarket
        self.fruits_data = []
        self.veg_data = []
        self.dairy_data = []
        self.drinks_data = []
        self.snacks_data = []
        # User data
        self.users = []
        # Shop Balance
        self.balance = 0
        self.sold_items = []

    def valid_input(self, prompt, pattern, error_message):
        value = input(prompt)
        if not re.match(pattern, value):
            print(error_message)
            return None
        return value
    #===================================================================================================================
    def login(self):
        print("\n--- Login ---")
        name = input("Enter username: ")
        password = input("Enter password: ")

        for user in self.users:
            if user.name == name and user.password == password:
                print(f"Welcome, {user.name}!")
                return user

        print("Incorrect username or password")
        return None
    #===================================================================================================================
    # For Admin and User:

    def view_fruits(self):
        print("\n--- Fruits ---")
        i = 0
        for item in self.fruits_data:
            i += 1
            print(f"{i}. {item.info()}")

    def view_vegetables(self):
        print("\n--- Vegetables ---")
        i = 0
        for item in self.veg_data:
            i += 1
            print(f"{i}. {item.info()}")

    def view_dairy(self):
        print("\n--- Dairy Products ---")
        i = 0
        for item in self.dairy_data:
            i += 1
            print(f"{i}. {item.info()}")

    def view_beverages(self):
        print("\n--- Beverages ---")
        i = 0
        for item in self.drinks_data:
            i += 1
            print(f"{i}. {item.info()}")

    def view_snacks(self):
        print("\n--- Snacks & Candy ---")
        i = 0
        for item in self.snacks_data:
            i += 1
            print(f"{i}. {item.info()}")
    #===================================================================================================================
    def add_product_admin(self):
        while True:
            print("\n-- Add Products Section --")
            print("1. Fruits")
            print("2. Vegetables")
            print("3. Dairy Products")
            print("4. Beverages")
            print("5. Snacks & Candy")
            print("0. Back to Admin menu")
            usr_input = input("Choose the type of product you want to add: ")
            if usr_input == "1":
                name = input("Name: ")
                price = int(input("Price (sums/kg): "))
                quantity = int(input("Quantity (in kg): "))
                fruit = Fruit(name, price, quantity)
                self.fruits_data.append(fruit)
                print("Fruit added:", fruit.info())

            elif usr_input == "2":
                name = input("Name: ")
                price = int(input("Price (sums/kg): "))
                quantity = int(input("Quantity (in kg): "))
                vegetable = Vegetable(name, price, quantity)
                self.veg_data.append(vegetable)
                print("Vegetable added:", vegetable.info())

            elif usr_input == "3":
                name = input("Name: ")
                price = int(input("Price (sums/pcs): "))
                quantity = int(input("Quantity (in pcs): "))
                dairy_product = Dairy(name, price, quantity)
                self.dairy_data.append(dairy_product)
                print("Dairy product added: ", dairy_product.info())

            elif usr_input == "4":
                name = input("Name: ")
                price = int(input("Price (sums/pcs): "))
                quantity = int(input("Quantity (in pcs): "))
                drink = Beverages(name, price, quantity)
                self.drinks_data.append(drink)
                print("Beverage added: ", drink.info())

            elif usr_input == "5":
                name = input("Name: ")
                price = int(input("Price (sums/pcs): "))
                quantity = int(input("Quantity (in pcs): "))
                snack = SnacksAndCandy(name, price, quantity)
                self.snacks_data.append(snack)
                print("Snack or Candy added: ", snack.info())
            else:
                break

    def view_product_admin(self):
        while True:
            self.view_fruits()
            self.view_vegetables()
            self.view_dairy()
            self.view_beverages()
            self.view_snacks()
            break

    def for_editing(self, f):
        choice = input("Enter what you want to edit (Name, Price or Quantity): ").lower()
        if choice == "name":
            new_name = self.valid_input("Enter the new name: ", r"^[A-Za-z0-9 ]+$","Name must be letters or numbers only")
            if new_name:
                f.name = new_name
                print("Updated")
        elif choice == "price":
            new_price = self.valid_input("Enter new price: ", r"^\d+$", "Price must be numbers only")
            if new_price:
                f.price = int(new_price)
                print("Updated")
        elif choice == "quantity":
            new_quantity = self.valid_input("Enter new quantity: ", r"^\d+$", "Quantity must be numbers only")
            if new_quantity:
                f.quantity = int(new_quantity)
                print("Updated")

    def edit_product_admin(self):
        while True:
            print("\n-- Edit Products Section --")
            print("1. Fruits")
            print("2. Vegetables")
            print("3. Dairy Products")
            print("4. Beverages")
            print("5. Snacks & Candy")
            print("0. Back to Customer menu")
            usr_input = input("\nChoose the type of the product you want to edit: ")
            if usr_input == "1":
                self.view_fruits()
                index_input = input("\nEnter the index of fruit you want to edit: ")
                index = int(index_input) - 1
                if index < 0 or index >= len(self.fruits_data):
                    print("out of index")
                    return
                item = self.fruits_data[index]
                self.for_editing(item)

            elif usr_input == "2":
                self.view_vegetables()
                index_input = input("Enter the index of Vegetable you want to edit: ")
                index = int(index_input) - 1
                if index < 0 or index >= len(self.veg_data):
                    print("out of index")
                    return
                item = self.veg_data[index]
                self.for_editing(item)

            elif usr_input == "3":
                self.view_dairy()
                index_input = input("\nEnter the index of Dairy Product you want to edit: ")
                index = int(index_input) - 1
                if index < 0 or index >= len(self.dairy_data):
                    print("out of index")
                    return
                item = self.dairy_data[index]
                self.for_editing(item)

            elif usr_input == "4":
                self.view_beverages()
                index_input = input("\nEnter the index of Beverage you want to edit: ")
                index = int(index_input) - 1
                if index < 0 or index >= len(self.drinks_data):
                    print("out of index")
                    return
                item = self.drinks_data[index]
                self.for_editing(item)

            elif usr_input == "5":
                self.view_snacks()
                index_input = input("\nEnter the index of Snack or Candy you want to edit: ")
                index = int(index_input) - 1
                if index < 0 or index >= len(self.snacks_data):
                    print("out of index")
                    return
                item = self.snacks_data[index]
                self.for_editing(item)
            else:
                break


    def remove_product_admin(self):
        while True:
            print("\n-- Edit Products Section --")
            print("1. Fruits")
            print("2. Vegetables")
            print("3. Dairy Products")
            print("4. Beverages")
            print("5. Snacks & Candy")
            print("0. Back to Customer menu")
            usr_input = input("\nChoose the type of the product you want to remove: ")

            if usr_input == "1":
                self.view_fruits()
                index_input = input("Enter the index of fruit you want to delete: ")
                if not index_input.isdigit():
                    print("Invalid number!")
                    return
                index = int(index_input) - 1
                if 0 <= index < len(self.fruits_data):
                    removed = self.fruits_data.pop(index)
                    print(f"Removed: {removed.name}")
                else:
                    print("Invalid option!!!")

            elif usr_input == "2":
                self.view_vegetables()
                index_input = input("Enter the index of vegetable you want to delete: ")
                if not index_input.isdigit():
                    print("Invalid number!")
                    return
                index = int(index_input) - 1
                if 0 <= index < len(self.veg_data):
                    removed = self.veg_data.pop(index)
                    print(f"Removed: {removed.name}")
                else:
                    print("Invalid option!!!")

            elif usr_input == "3":
                self.view_dairy()
                index_input = input("Enter the index of dairy product you want to delete: ")
                if not index_input.isdigit():
                    print("Invalid number!")
                    return
                index = int(index_input) - 1
                if 0 <= index < len(self.dairy_data):
                    removed = self.dairy_data.pop(index)
                    print(f"Removed: {removed.name}")
                else:
                    print("Invalid option!!!")

            elif usr_input == "4":
                self.view_beverages()
                index_input = input("Enter the index of beverage you want to delete: ")
                if not index_input.isdigit():
                    print("Invalid number!")
                    return
                index = int(index_input) - 1
                if 0 <= index < len(self.drinks_data):
                    removed = self.drinks_data.pop(index)
                    print(f"Removed: {removed.name}")
                else:
                    print("Invalid option!!!")

            elif usr_input == "5":
                self.view_snacks()
                index_input = input("Enter the index of snack or candy you want to delete: ")
                if not index_input.isdigit():
                    print("Invalid number!")
                    return
                index = int(index_input) - 1
                if 0 <= index < len(self.snacks_data):
                    removed = self.snacks_data.pop(index)
                    print(f"Removed: {removed.name}")
                else:
                    print("Invalid option!!!")
            else:
                break

    def view_shop_balance_admin(self):
        print("\n--- Market Balance ---")
        print(f"The current balance: {self.balance}")

    def view_sold_items_admin(self):
        print("\n--- Sold Items ---")
        if self.sold_items:
            for item in self.sold_items:
                name, total, basket = item
                print(f"{name} bought items worth: {total} sums")
                for product, qty in basket:
                    print(f"   - {product.name} x{qty} = {product.price * qty} sums")
        else:
            print("No items")


    #===================================================================================================================

    def view_and_buy_products_user(self, customer: User):
        while True:
            print("\n-- View Products Section --")
            print("1. Fruits")
            print("2. Vegetables")
            print("3. Dairy Products")
            print("4. Beverages")
            print("5. Snacks & Candy")
            print("0. Back to Customer menu")
            sub_choice = input("Your choice: ")
            if sub_choice == "1":
                self.view_fruits()
                print("0. Back")
                pr = input("Choose Product you want to buy (or press 0 to go back): ")
                if pr == "0":
                    continue
                else:
                    index = int(pr) - 1
                    chosen_product = self.fruits_data[index]
                    qty = int(input("Quantity: "))
                    customer.add_to_basket(chosen_product, qty)

            elif sub_choice == "2":
                self.view_vegetables()
                print("0. Back")
                pr = input("Choose Product you want to buy (or press 0 to go back): ")
                if pr == "0":
                    continue
                else:
                    index = int(pr) - 1
                    chosen_product = self.veg_data[index]
                    qty = int(input("Quantity: "))
                    customer.add_to_basket(chosen_product, qty)

            elif sub_choice == "3":
                self.view_dairy()
                print("0. Back")
                pr = input("Choose Product you want to buy (or press 0 to go back): ")
                if pr == "0":
                    continue
                else:
                    index = int(pr) - 1
                    chosen_product = self.dairy_data[index]
                    qty = int(input("Quantity: "))
                    customer.add_to_basket(chosen_product, qty)

            elif sub_choice == "4":
                self.view_beverages()
                print("0. Back")
                pr = input("Choose Product you want to buy (or press 0 to go back): ")
                if pr == "0":
                    continue
                else:
                    index = int(pr) - 1
                    chosen_product = self.drinks_data[index]
                    qty = int(input("Quantity: "))
                    customer.add_to_basket(chosen_product, qty)

            elif sub_choice == "5":
                self.view_snacks()
                print("0. Back")
                pr = input("Choose Product you want to buy (or press 0 to go back): ")
                if pr == "0":
                    continue
                else:
                    index = int(pr) - 1
                    chosen_product = self.snacks_data[index]
                    qty = int(input("Quantity: "))
                    customer.add_to_basket(chosen_product, qty)
            else:
                break

    def checkout(self, customer: User):
        total = sum(p.price * q for p, q in customer.basket)
        print("\n--- Receipt ---")
        for product, quantity in customer.basket:
            print(f"{product.name} x{quantity} = {product.price * quantity} sums")
        print(f"Total: {total} sums")
        confirmation = input("Press any key to proceed: ")
        if confirmation:
            print(f"Your balance: {customer.balance}")
            if customer.balance >= total:
                customer.balance -= total
                self.balance += total
                self.sold_items.append((customer.name, total, customer.basket.copy()))
                print(f"Payment done!!! Your remaining balance: {customer.balance}")
                customer.basket.clear()
                return True
            else:
                print("Not enough balance.")
                return False
        print("Payment failed. ")
        return False

shop = Shop("Korzinka", 2534)
shop.users = user_data
shop.fruits_data = fruits
shop.veg_data = veg
shop.dairy_data = dairy
shop.drinks_data = drinks
shop.snacks_data = snacks

def admin_menu(market):
    while True:
        print("\n--- Admin Menu ---")
        print("1. View Products")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Edit Product")
        print("5. View Balance")
        print("6. View Sold Items")
        print("0. Logout")
        choice = input("Enter choice: ")
        if choice == "1":
            market.view_product_admin()
        elif choice == "2":
            market.add_product_admin()
        elif choice == "3":
            market.remove_product_admin()
        elif choice == "4":
            market.edit_product_admin()
        elif choice == "5":
            market.view_shop_balance_admin()
        elif choice == "6":
            market.view_sold_items_admin()
        elif choice == "0":
            break

def user_menu(market, customer: User):
    while True:
        print("\n--- Customer Menu ---")
        print("1. View and Buy Products in the Market")
        print("2. View Basket")
        print("3. Proceed to payment")
        print("0. Log out")
        choice = input("Your choice: ")
        if choice == "1":
            market.view_and_buy_products_user(customer)
        elif choice == "2":
            customer.view_basket()
        elif choice == "3":
            market.checkout(customer)
        else:
            break


def main(market):
    while True:
        print("1. Login")
        print("0. Quit Program")
        choice = input("Enter choice: ")
        if choice == "1":
            user = shop.login()
            if not user:
                return
            if user.types == "admin":
                admin_menu(shop)
            elif user.types == "customer":
                user_menu(shop, user)
