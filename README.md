# Zepto LLD (Python)

A low-level design of a quick-commerce system like Zepto, built in Python. It covers dark stores, inventory management, restocking, carts and order placement.

## Features

- Find dark stores near a user, sorted by distance
- Manage stock per dark store (add, remove, check)
- Restock automatically using swappable strategies
- Place an order from the nearest store that has every item in stock
- Stock is deducted only after the whole order is confirmed, so there are no half-done orders

## Design

The class design is based on the LLD walkthrough in [Build Zepto | 10-Mins Quick Commerce | Inventory Management | System Design](https://youtu.be/FcbsppIX0bg?si=_LUyFcZS6jQDSfsg) by Coder Army.
The Python implementation, project structure and tests are my own.

### Design patterns used

| Pattern                   | Where                                                                               | Why                                                                                                                 |
| ------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Strategy                  | `ReplenishStrategy` with `ThresholdReplenishStrategy` and `WeeklyReplenishStrategy` | Each dark store can use a different restocking rule without changing `DarkStore`                                    |
| Repository / Bridge-style | `InventoryStore`, `DBInventoryStore`, `InventoryManager`                            | Storage is separated from the manager, so it can be swapped (for example Redis) without touching `InventoryManager` |
| Factory (simple)          | `ProductFactory`                                                                    | Builds `Product` objects from a sku in one place                                                                    |
| Singleton                 | `DarkStoreManager`, `OrderManager`                                                  | Only one shared instance of each manager                                                                            |
| Facade                    | `InventoryManager`, `OrderManager`                                                  | Simple entry points that hide the details behind them                                                               |
| Dependency injection      | `InventoryManager(store)`, `DarkStore(..., mgr, strategy)`                          | Classes receive their dependencies instead of creating them                                                         |

## Project structure

```
zeptodesign/
├── main.py            # demo of the order flow
├── test_flow.py       # end-to-end checks
├── models/            # Product, User, Cart, Order, DeliveryPartner
├── factories/         # ProductFactory
├── inventory/         # InventoryStore, DBInventoryStore, InventoryManager
├── strategies/        # ReplenishStrategy and implementations
├── dark_store/        # DarkStore, DarkStoreManager
└── services/          # OrderManager
```

## How to run

Requires Python 3.8 or higher. No external libraries.

```bash
python main.py        # demo
python test_flow.py   # full test of the flow
```

## Order flow

1. The user adds items to their cart.
2. `OrderManager` asks `DarkStoreManager` for stores within range.
3. Stores are sorted by distance, and the first one with every item in stock is chosen.
4. Stock is deducted, the order is created and the cart is cleared.
5. If no store can fulfil the order, a `ValueError` is raised and nothing changes.

## Possible improvements

- Thread safety (locking) so two simultaneous orders can't take the same stock
- Delivery partner assignment strategy
- Split orders across multiple stores
- Order status (placed, packed, delivered), possibly using the State pattern
- Notifications on order status changes (Observer pattern)
- A real database in place of `DBInventoryStore`'s in-memory dicts
