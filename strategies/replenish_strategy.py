from abc import ABC, abstractmethod
from inventory.inventory_manager import InventoryManager


class ReplenishStrategy(ABC):

    @abstractmethod
    def replenish(self, mgr: InventoryManager, items: dict):
        pass