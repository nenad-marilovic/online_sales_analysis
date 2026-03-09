from product import Product
from product_manager import ProductManager
from cart import Cart

pm = ProductManager()
pm.add_product(Product("Tablet", 500, 15))
pm.add_product(Product("Headphones", 80, 40))
pm.add_product(Product("Webcam", 60, 25))
pm.add_product(Product("External Hard Drive", 120, 18))
pm.add_product(Product("Smartphone", 900, 12))

c = Cart()
c.add_item(pm.available_products[1])
c.add_item(pm.available_products[3])
c.add_item(pm.available_products[4])

print(f"Total value: {c.total_value()}")
c.display_items()
