class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


product = Product("Notebook", 2.50, 4)
print(f"{product.name}: GBP {product.total_price():.2f}")
