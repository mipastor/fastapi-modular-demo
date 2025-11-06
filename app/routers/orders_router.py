from app.core.helpers import standard_response
from fastapi import APIRouter
from app.models.order_model import Order
from app.services.orders_service import get_orders, create_order, calculate_total
from app.core.exceptions import BadRequestError

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.get("/", response_model=list[Order])
def list_orders():
    order = get_orders()
    return standard_response("success", data=order)

@router.post("/", response_model=Order)
def create_new_order(order: Order):
    order.total = calculate_total(order.items)
    if order.total == 0:
        raise BadRequestError(message="Número de ítems")
    created = create_order(order)
    return standard_response("success", data=created, message="Order created successfully")
