class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product, "added successfully!")

    def list_products(self):
        print("\nAvailable Products:")
        for product in self.products:
            print("-", product)


shop1 = Shop()

shop1.add_product("Laptop")
shop1.add_product("Mobile")
shop1.add_product("Headphones")

shop1.list_products()