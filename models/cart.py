from factories.product_factory import ProductFactory


class Cart:
    def __init__(self):
        self.items = {}   # sku -> quantity

    def add_item(self, sku: int, qty: int):
        self.items[sku] = self.items.get(sku, 0) + qty

    def get_total(self) -> float:
        total = 0.0
        for sku, qty in self.items.items():
            product = ProductFactory.create_product(sku)
            total += product.price * qty
        return total

    def get_items(self) -> dict:
        return self.items