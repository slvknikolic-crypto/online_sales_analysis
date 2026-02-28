from product import Product


class ProductManager:
    def __init__(self):
        self.products: list[Product] = []

    def add_product(self, product: Product) -> None:
        self.products.append(product)

    def show_products(self) -> None:
        if not self.products:
            print("No products available.")
            return
        for p in self.products:
            print(p.display_info())

    def total_inventory_value(self) -> float:
        return sum(p.price * p.quantity for p in self.products)