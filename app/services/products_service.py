from app.models.product_model import Product

products = [
    Product(id=1, name="Keyboard", category="Accessories", price=50.0),
    Product(id=2, name="Monitor", category="Display", price=200.0),
]

def get_all_products():
    return products

def get_product_by_id(product_id: int):
    for product in products:
        if product.id == product_id:
            return product
    return None

