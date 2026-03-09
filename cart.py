class Cart:
    cart_items = []

    def add_item(self, product):
        self.cart_items.append(product)

    def total_value(self):
        return sum(item.price * item.quantity for item in self.cart_items)

    def display_items(self):
        print("Cart items:")
        for i in self.cart_items:
            print(f"Name: {i.name}, Price: {i.price}, Quantity: {i.quantity}")
