from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Laptop", 1200, 5))
    manager.add_product(Product("Mouse", 25, 40))
    manager.add_product(Product("Keyboard", 80, 12))

    manager.show_products()
    print(f"Total inventory value: {manager.total_inventory_value():.2f}")


if __name__ == "__main__":
    main()