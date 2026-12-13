import math
from inventory.inventory_manager import InventoryManager
from strategies.replenish_strategy import ReplenishStrategy


class DarkStore:
    def __init__(self, name: str, x: float, y: float,
                 mgr: InventoryManager, strategy: ReplenishStrategy):
        self.name = name
        self.x = x
        self.y = y
        self.mgr = mgr
        self.strategy = strategy

    def get_all_products(self):
        return self.mgr.get_available_products()

    def distance_to(self, ux: float, uy: float) -> float:
        return math.sqrt((self.x - ux) ** 2 + (self.y - uy) ** 2)

    def run_replenish(self, items: dict):
        self.strategy.replenish(self.mgr, items)