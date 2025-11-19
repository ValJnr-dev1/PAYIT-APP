# from pydantic import BaseModel
# from datetime import datetime
# from typing import Optional
# from enum import Enum

# class ProductCategory(str, Enum):
#     fruit = "fruit"
#     vegetable = "vegetable"
#     grain = "grain"
#     dairy = "dairy"
#     meat = "meat"

# class ProductBase(BaseModel):
#     name: str
#     price: int
#     category: ProductCategory
#     quantity: int
#     farmer_id: int

# class ProductCreate(ProductBase):
#     pass

# class Product(ProductBase):
#     id: int
#     created_at: datetime
#     updated_at: datetime

#     class Config:
#         from_attributes = True

# app/schemas/product.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ProductBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: Optional[str] = None
    price: int = Field(..., gt=0, description="Price in kobo (e.g. 50000 = ₦500)")
    quantity: int = Field(..., ge=0)
    image_url: Optional[str] = None
    is_available: bool = True

class ProductCreate(ProductBase):
    farmer_id: int = Field(..., gt=0, description="ID of the farmer who owns this product")

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None
    quantity: Optional[int] = None
    image_url: Optional[str] = None
    is_available: Optional[bool] = None

class ProductResponse(ProductBase):
    id: int
    farmer_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True