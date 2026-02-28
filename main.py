from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 1200, 5))
    manager.add_product(Product("Mouse", 25, 40))
    manager.add_product(Product("Keyboard", 80, 12))
    manager.add_product(Product("Monitor", 300, 7))

    cart = Cart()

    # tri proizvoda iz liste dostupnih
    cart.add_to_cart(manager.products[0])
    cart.add_to_cart(manager.products[1])
    cart.add_to_cart(manager.products[3])

    cart.show_cart()
    print(f"\nTotal to pay: {cart.total_value():.2f}")


if __name__ == "__main__":
    main()