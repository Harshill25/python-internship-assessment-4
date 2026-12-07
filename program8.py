class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def apply_discount(self, discount):
        discount_amount = self.price * discount / 100
        self.price -= discount_amount
        print("Brand:", self.brand)
        print("Discount:", discount, "%")
        print("Final Price:", self.price)


laptop1 = Laptop("HP", 50000)

laptop1.apply_discount(10)