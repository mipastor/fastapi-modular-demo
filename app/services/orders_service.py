from app.models.order_model import Order, OrderItem
from app.services.products_service import get_product_by_id

orders = []

def calculate_total(order_items):
    total = 0
    for item in order_items:
        product = get_product_by_id(item.product_id)
        if product:
            total += product.price * item.quantity
    return total

def create_order(order: Order):
    orders.append(order)
    return order

def get_orders():
    return orders
