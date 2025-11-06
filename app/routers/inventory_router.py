from app.core.helpers import standard_response
from fastapi import APIRouter
from app.models.inventory_item import InventoryItem
from app.services.inventory_service import get_inventory_items, get_item_by_id
from app.core.exceptions import NotFoundError

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.get("/", response_model=list[InventoryItem])
def read_inventory():
    invitems = get_inventory_items()
    return standard_response("success", data=invitems)

@router.get("/{item_id}", response_model=InventoryItem)
def read_item(item_id: int):
    item = get_item_by_id(item_id)
    if not item:
        raise NotFoundError(message=f"Product with ID {item_id} not found")
    return standard_response("success", data=item)


