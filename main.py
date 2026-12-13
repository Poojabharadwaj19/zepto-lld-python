from factories.product_factory import ProductFactory
from inventory.db_inventory_store import DBInventoryStore
from inventory.inventory_manager import InventoryManager
from strategies.threshold_replenish_strategy import ThresholdReplenishStrategy
from strategies.weekly_replenish_strategy import WeeklyReplenishStrategy
from darkstore.dark_store import DarkStore
from darkstore.dark_store_manager import DarkStoreManager
from models.user import User
from models.delivery_partner import DeliveryPartner
from services.order_manager import OrderManager


def section(title):
    print(f"\n=== {title} ===")


# ---------- 1. Product factory ----------
section("1. ProductFactory")
milk = ProductFactory.create_product(101)
print(milk)
assert milk.name == "Milk" and milk.price == 30.0

try:
    ProductFactory.create_product(999)
except ValueError as e:
    print("Expected error:", e)

# ---------- 2. Setup: two dark stores ----------
section("2. Setup dark stores")

andheri_mgr = InventoryManager(DBInventoryStore())
andheri_mgr.add_stock(101, 10)   # milk
andheri_mgr.add_stock(102, 5)    # bread

bandra_mgr = InventoryManager(DBInventoryStore())
bandra_mgr.add_stock(101, 20)    # milk
bandra_mgr.add_stock(102, 20)    # bread
bandra_mgr.add_stock(103, 30)    # eggs

andheri = DarkStore("Andheri", 0, 0, andheri_mgr, ThresholdReplenishStrategy(10))
bandra = DarkStore("Bandra", 10, 10, bandra_mgr, WeeklyReplenishStrategy())

dsm = DarkStoreManager()
dsm.add_store(andheri)
dsm.add_store(bandra)

assert andheri_mgr.check_stock(101) == 10
assert bandra_mgr.check_stock(103) == 30
print("Stores created: Andheri and Bandra")

# ---------- 3. Singletons ----------
section("3. Singletons")
assert DarkStoreManager() is dsm
assert OrderManager() is OrderManager()
print("DarkStoreManager and OrderManager are singletons")

# ---------- 4. Nearby stores ----------
section("4. Nearby stores")
user = User("Pooja", 1, 1)

near = dsm.get_nearby_stores(user.x, user.y, 5)
print([s.name for s in near])
assert [s.name for s in near] == ["Andheri"]

far = dsm.get_nearby_stores(user.x, user.y, 20)
print([s.name for s in far])
assert len(far) == 2

# ---------- 5. Cart ----------
section("5. Cart")
user.cart.add_item(101, 2)    # 2 milk  = 60
user.cart.add_item(102, 1)    # 1 bread = 25
print(user.cart.get_items(), user.cart.get_total())
assert user.cart.get_total() == 85.0

# ---------- 6. Place an order (Andheri is closest and has stock) ----------
section("6. Place order")
om = OrderManager()
order1 = om.place_order(user, user.cart, dsm, [DeliveryPartner("Amit")])
print("Order id:", order1.order_id, "| items:", order1.items, "| total:", order1.total)

assert order1.order_id == 1
assert order1.total == 85.0
assert andheri_mgr.check_stock(101) == 8
assert andheri_mgr.check_stock(102) == 4
assert user.cart.get_items() == {}       # cart emptied
print("Andheri stock after order -> milk:", andheri_mgr.check_stock(101),
      "bread:", andheri_mgr.check_stock(102))

# ---------- 7. Order that needs a farther store ----------
section("7. Fallback to a farther store")
user.cart.add_item(103, 2)    # eggs, only Bandra has them

try:
    om.place_order(user, user.cart, dsm)          # default range is 5
except ValueError as e:
    print("Expected error:", e)
assert user.cart.get_items() == {103: 2}          # cart untouched after failure

order2 = om.place_order(user, user.cart, dsm, max_distance=20)
print("Order id:", order2.order_id, "| total:", order2.total)
assert order2.order_id == 2
assert order2.total == 120.0
assert bandra_mgr.check_stock(103) == 28

# ---------- 8. Failure cases ----------
section("8. Failure cases")
try:
    om.place_order(user, user.cart, dsm)          # cart is empty now
except ValueError as e:
    print("Expected error:", e)

user.cart.add_item(101, 100)                      # more milk than any store has
try:
    om.place_order(user, user.cart, dsm, max_distance=20)
except ValueError as e:
    print("Expected error:", e)
user.cart.get_items().clear()

# ---------- 9. Replenishment strategies ----------
section("9. Replenishment")

# Threshold(10): milk (8) and bread (4) are both below 10, so both get restocked
andheri.run_replenish({101: 20, 102: 15})
print("Andheri -> milk:", andheri_mgr.check_stock(101),
      "bread:", andheri_mgr.check_stock(102))
assert andheri_mgr.check_stock(101) == 28
assert andheri_mgr.check_stock(102) == 19

# Threshold again: both are now above 10, so nothing changes
andheri.run_replenish({101: 20, 102: 15})
assert andheri_mgr.check_stock(101) == 28
assert andheri_mgr.check_stock(102) == 19
print("Threshold skips items that are above the limit")

# Weekly: always adds, no condition
bandra.run_replenish({103: 10})
print("Bandra eggs:", bandra_mgr.check_stock(103))
assert bandra_mgr.check_stock(103) == 38

# ---------- 10. Order history ----------
section("10. Order history")
print("Total orders placed:", len(om.orders))
assert len(om.orders) == 2

print("\nALL TESTS PASSED")