from factories.product_factory import ProductFactory
from inventory.inventory_store import InventoryStore


class InventoryManager:
    def __init__(self, store: InventoryStore):
        self.store = store

    def add_stock(self, sku: int, qty: int):
        product = ProductFactory.create_product(sku)
        self.store.add_product(product, qty)

    def remove_stock(self, sku: int, qty: int):
        self.store.remove_product(sku, qty)

    def check_stock(self, sku: int) -> int:
        return self.store.check_stock(sku)

    def get_available_products(self):
        return [
            product
            for product in self.store.list_all_products()
            if self.store.check_stock(product.sku) > 0
        ]