from darkstore.dark_store import DarkStore
from darkstore.dark_store_manager import DarkStoreManager
from inventory.db_inventory_store import DBInventoryStore
from inventory.inventory_manager import InventoryManager
from models.delivery_partner import DeliveryPartner
from models.user import User
from services.order_manager import OrderManager
from strategies.threshold_replenish_strategy import ThresholdReplenishStrategy


def main():
    # one dark store with some stock
    mgr = InventoryManager(DBInventoryStore())
    mgr.add_stock(101, 10)   # milk
    mgr.add_stock(102, 5)    # bread

    dsm = DarkStoreManager()
    dsm.add_store(DarkStore("Andheri", 0, 0, mgr, ThresholdReplenishStrategy(3)))

    # a user fills a cart
    user = User("Pooja", 1, 1)
    user.cart.add_item(101, 2)
    user.cart.add_item(102, 1)
    print("Cart total:", user.cart.get_total())

    # place the order
    order = OrderManager().place_order(user, user.cart, dsm, [DeliveryPartner("Amit")])
    print(f"Order #{order.order_id} placed for {order.user.name}, total Rs {order.total}")
    print("Milk left:", mgr.check_stock(101))
    print("Bread left:", mgr.check_stock(102))


if __name__ == "__main__":
    main()