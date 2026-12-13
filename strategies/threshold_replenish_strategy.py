from strategies.replenish_strategy import ReplenishStrategy
from inventory.inventory_manager import InventoryManager

class ThresholdReplenishStrategy(ReplenishStrategy):
  def __init__(self,threshold:int):
    self.threshold=threshold

  def replenish(self, mgr: InventoryManager, items:dict):
    for sku,qty in items.items():
      if mgr.check_stock(sku)<self.threshold:
        mgr.add_stock(sku,qty)
