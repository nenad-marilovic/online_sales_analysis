from product import Product
from product_manager import ProductManager

pm = ProductManager()
pm.add_product(Product("Tablet", 500, 15))
pm.add_product(Product("Headphones", 80, 40))
pm.add_product(Product("Webcam", 60, 25))
pm.add_product(Product("External Hard Drive", 120, 18))
pm.add_product(Product("Smartphone", 900, 12))

pm.display_products()
print(f"Total value: {pm.total_value()}")
