from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    # promenjeni proizvodi / količine
    manager.add_product(Product("Laptop Pro", 1500, 3))
    manager.add_product(Product("Mouse Pro", 30, 25))
    manager.add_product(Product("Keyboard Pro", 90, 10))
    manager.add_product(Product("Monitor Pro", 320, 5))


if __name__ == "__main__":
    main()