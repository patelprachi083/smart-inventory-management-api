from typing import List
from pydantic import BaseModel, Field


class ProductBase(BaseModel):

    name: str = Field(..., min_length=2, max_length=150)

    description: str | None = Field(default=None, max_length=500)

    price: float = Field(..., gt=0)

    sku: str = Field(..., min_length=2, max_length=50)

    status: bool = True

    category_id: int

    image: str | None = None


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):

    name: str | None = None
    description: str | None = None
    price: float | None = None
    sku: str | None = None
    status: bool | None = None
    category_id: int | None = None
    image: str | None = None


class ProductResponse(ProductBase):

    id: int

    model_config = {
        "from_attributes": True
    }

class ProductListResponse(BaseModel):

    page: int

    limit: int

    total_records: int

    total_pages: int

    items: List[ProductResponse]


class APIResponse(BaseModel):

    success: bool

    message: str

    data: ProductListResponse