class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        return f"Name: {self.name}, Price: {self.price}, Quantity: {self.quantity}"

    def set_quantity(self, quantity):
        self.quantity = quantity
