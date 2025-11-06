from pydantic import BaseModel, Field

class InventoryItem(BaseModel):
    id: int
    name: str = Field(..., min_length=3, example="Laptop")
    stock: int = Field(..., ge=0, example=10)
    price: float = Field(..., gt=0, example=999.99)

