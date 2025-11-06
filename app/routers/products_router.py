from app.core.helpers import standard_response
from fastapi import APIRouter
from app.models.product_model import Product
from app.services.products_service import get_all_products, get_product_by_id
from app.core.exceptions import NotFoundError

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=list[Product])
def read_products():
    items = get_all_products()
    return standard_response("success", data=items)

@router.get("/{product_id}", response_model=Product)
def read_product(product_id: int):
    product = get_product_by_id(product_id)
    if not product:
        raise NotFoundError(message=f"Product with ID {product_id} not found")
    return standard_response("success", data=product)

