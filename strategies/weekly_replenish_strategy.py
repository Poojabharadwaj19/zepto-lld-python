from strategies.replenish_strategy import ReplenishStrategy
from inventory.inventory_manager import InventoryManager

class  WeeklyReplenishStrategy(ReplenishStrategy):
  def replenish(self, mgr:InventoryManager, items:dict):
    for sku,qty in items.items():
      mgr.add_stock(sku,qty)