from dataclasses import dataclass, field
from models.cart import Cart


@dataclass
class User:
    name: str
    x: float
    y: float
    cart: Cart = field(default_factory=Cart)