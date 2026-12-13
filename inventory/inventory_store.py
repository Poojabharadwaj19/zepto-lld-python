from abc import ABC, abstractmethod
from models.product import Product


class InventoryStore(ABC):

    @abstractmethod
    def add_product(self, product: Product, qty: int):
        pass

    @abstractmethod
    def remove_product(self, sku: int, qty: int):
        pass

    @abstractmethod
    def check_stock(self, sku: int) -> int:
        pass

    @abstractmethod
    def list_all_products(self):
        pass