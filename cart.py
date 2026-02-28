from product import Product


class Cart:
    def __init__(self):
        self.cart_items: list[Product] = []

    def add_to_cart(self, product: Product) -> None:
        self.cart_items.append(product)

    def total_value(self) -> float:
        return sum(p.price for p in self.cart_items)

    def show_cart(self) -> None:
        if not self.cart_items:
            print("Cart is empty.")
            return

        print("=== CART ===")
        for p in self.cart_items:
            print(f"{p.name} | price: {p.price:.2f}")