class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)

    def display_info(self) -> str:
        return f"{self.name} | price: {self.price:.2f} | qty: {self.quantity}"

    def update_quantity(self, amount: int) -> None:
        amount = int(amount)
        new_qty = self.quantity + amount
        if new_qty < 0:
            raise ValueError("Quantity cannot be negative.")
        self.quantity = new_qty