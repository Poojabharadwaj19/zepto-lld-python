from models.product import Product

class ProductFactory:
  CATALOG={
      101: ("Milk", 30.0),
      102: ("Bread", 25.0),
      103: ("Eggs", 60.0),
      104: ("Butter", 55.0),
      105: ("Rice", 120.0),
  }

  @staticmethod
  def create_product(sku:int) ->Product:
    if sku not in ProductFactory.CATALOG:
      raise ValueError(f"Product with sku {sku} not found")
    
    name,price =ProductFactory.CATALOG[sku]
    return Product(sku,name,price)

