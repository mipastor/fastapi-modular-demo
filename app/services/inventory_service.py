from app.models.inventory_item import InventoryItem

# Mock database
inventory = [
    InventoryItem(id=1, name="Laptop", stock=10, price=1200.0),
    InventoryItem(id=2, name="Mouse", stock=50, price=25.0)
]

def get_inventory_items():
    return inventory

def get_item_by_id(item_id: int):
    for item in inventory:
        if item.id == item_id:
            return item
    return None
