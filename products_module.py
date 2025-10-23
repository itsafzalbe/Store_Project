class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Fruit(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def info(self):
        return f"{self.name}, Price: {self.price} sums per kg, Quantity: {self.quantity}kg"

class Vegetable(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def info(self):
        return f"{self.name}, Price: {self.price} sums per kg, Quantity: {self.quantity}kg"

class Dairy(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def info(self):
        return f"{self.name}, Price: {self.price} sums per pcs, Quantity: {self.quantity}pcs"

class Beverages(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def info(self):
        return f"{self.name}, Price: {self.price} sums per pcs, Quantity: {self.quantity}pcs"

class SnacksAndCandy(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price, quantity)
    def info(self):
        return f"{self.name}, Price: {self.price} sums per pcs, Quantity: {self.quantity}pcs"

fruit1 = Fruit("Apple", 13_000, 200)
fruit2 = Fruit("Cherry", 23_000, 194)
fruit3 = Fruit("Banana", 21_000, 135)
fruit4 = Fruit("Peach", 19_000, 219)
fruit5 = Fruit("Mango", 49_000, 92)
fruit6 = Fruit("Dragon Fruit", 45_000, 75)
fruit7 = Fruit("Pear", 34_000, 320)
fruit8 = Fruit("Strawberry", 56_000, 145)
fruit9 = Fruit("Orange", 33_000, 190)

veg1 = Vegetable("Onion", 5_000, 190)
veg2 = Vegetable("Tomato", 9_000, 190)
veg3 = Vegetable("Potato", 8_000, 190)
veg4 = Vegetable("Garlic", 32_000, 98)
veg5 = Vegetable("Carrot", 4_500, 150)
veg6 = Vegetable("Mushroom", 44_000, 111)
veg7 = Vegetable("Cucumber", 14_000, 134)

dairy1 = Dairy("Milk 1L", 12_000, 65)
dairy2 = Dairy("Cheese 200gr", 23_000, 50)
dairy3 = Dairy("Butter 200gr", 45_000, 45)
dairy4 = Dairy("Kefir 1L", 15_000, 75)
dairy5 = Dairy("Yoghurt 150gr", 18_000, 50)

bev1 = Beverages("Coca Cola 1l", 12_000, 85)
bev2 = Beverages("Pepsi 1l", 13_000, 65)
bev3 = Beverages("Fanta 1l", 13_000, 60)
bev4 = Beverages("Water 10l", 14_000, 50)
bev5 = Beverages("Energy Drink Monster 450ml", 15_000, 39)
bev6 = Beverages("Apple Juice 1l", 23_000, 40)
bev7 = Beverages("Vodka 1l", 45_000, 23)

snack1 = SnacksAndCandy("Cheers Potato chips", 23_000, 34)
snack2 = SnacksAndCandy("Qurut 45gr", 13_000, 45)
snack3 = SnacksAndCandy("Snickers", 9_000, 56)
snack4 = SnacksAndCandy("Twix", 12_000, 46)
snack5 = SnacksAndCandy("Ermak Nuts", 29_000, 34)
snack6 = SnacksAndCandy("Nutella 90gr", 45_000, 56)

fruits = [fruit1, fruit2, fruit3, fruit4, fruit5, fruit6, fruit7, fruit8, fruit9]
veg = [veg1, veg2, veg3, veg4, veg5, veg6, veg7]
dairy = [dairy1, dairy2, dairy3, dairy4, dairy5]
drinks = [bev1, bev2, bev3, bev4, bev5, bev6, bev7]
snacks = [snack1, snack2, snack3, snack4, snack5, snack6]