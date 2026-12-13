from darkstore.dark_store import DarkStore


class DarkStoreManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.stores = []
        return cls._instance

    def add_store(self, store: DarkStore):
        self.stores.append(store)

    def get_nearby_stores(self, ux: float, uy: float, max_d: float):
        return [
            store
            for store in self.stores
            if store.distance_to(ux, uy) <= max_d
        ]