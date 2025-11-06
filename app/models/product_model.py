from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    name: str = Field(..., min_length=3)
    category: str = Field(..., min_length=3)
    price: float = Field(..., gt=0)

