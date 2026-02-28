from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    manager = ProductManager()

    # proizvodi iz main grane (izmenjeni)
    manager.add_product(Product("Laptop Pro", 1500, 3))
    manager.add_product(Product("Mouse Pro", 30, 25))
    manager.add_product(Product("Keyboard Pro", 90, 10))
    manager.add_product(Product("Monitor Pro", 320, 5))

    cart = Cart()

    # tri proizvoda iz liste dostupnih
    cart.add_to_cart(manager.products[0])
    cart.add_to_cart(manager.products[1])
    cart.add_to_cart(manager.products[3])

    cart.show_cart()
    print(f"\nTotal to pay: {cart.total_value():.2f}")


if __name__ == "__main__":
    main()