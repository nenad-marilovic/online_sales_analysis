class ProductManager:
    available_products = []

    def add_product(self, product):
        self.available_products.append(product)

    def display_products(self):
        print("Available products:")
        for p in self.available_products:
            print(f"Name: {p.name}, Price: {p.price}, Quantity: {p.quantity}")

    def total_value(self):
        return sum(item.price * item.quantity for item in self.available_products)

    def remove_product(self, name):
        for p in self.available_products:
            if p.name == name:
                self.available_products.remove(p)
