from inventory.inventory_store import InventoryStore
from models.product import Product


class DBInventoryStore(InventoryStore):
    def __init__(self):
        self.stocks = {}      # sku -> quantity
        self.products = {}    # sku -> Product

    def add_product(self, product: Product, qty: int):
        self.products[product.sku] = product
        self.stocks[product.sku] = self.stocks.get(product.sku, 0) + qty

    def remove_product(self, sku: int, qty: int):
        current = self.stocks.get(sku, 0)
        if current < qty:
            raise ValueError(f"Not enough stock for sku {sku}")
        self.stocks[sku] = current - qty

    def check_stock(self, sku: int) -> int:
        return self.stocks.get(sku, 0)

    def list_all_products(self):
        return list(self.products.values())