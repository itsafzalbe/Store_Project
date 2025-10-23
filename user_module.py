class User:
    def __init__(self, name, phone, balance, types, password):
        self.name = name
        self.password = password
        self.phone = phone
        self.basket = []
        self.balance = balance
        self.types = types
    def info(self):
        return f"Name: {self.name}, Phone: {self.phone}, Balance: {self.balance}"

    def add_to_basket(self, product, quantity):
        if product.quantity >= quantity:
            self.basket.append((product, quantity))
            product.quantity -= quantity
            print(f"{quantity} {product.name} added to basket.")
        else:
            print("Not enough in stock.")

    def view_basket(self):
        if not self.basket:
            print("\nYour basket is empty.")
            return

        print("\n--- Your Basket ---")
        total = 0
        for product, qty in self.basket:
            subtotal = product.price * qty
            print(f"{product.name} x{qty} = {subtotal} sums")
            total += subtotal
        print(f"Total: {total} sums")

admin = User("admin", "+998 91 280 08 24", 0, "admin", "7777")
user1 = User("David", "+998 93 234 55 67", 1_500_000, "customer", "1234")
user2 = User("Sarah", "+998 99 864 68 79", 2_000_000, "customer", "1234")

user_data = [admin, user1, user2]