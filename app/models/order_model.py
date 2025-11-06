from pydantic import BaseModel, Field
from typing import List

class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(..., ge=1)

class Order(BaseModel):
    id: int
    customer_name: str = Field(..., min_length=3)
    items: List[OrderItem]
    total: float

    
