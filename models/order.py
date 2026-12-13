from dataclasses import dataclass
from models.user import User


@dataclass
class Order:
    order_id: int
    user: User
    items: list       # list of (sku, qty) tuples
    partners: list    # list of DeliveryPartner
    total: float