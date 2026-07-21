from pydantic import BaseModel, Field


class InventoryBase(BaseModel):

    quantity: int = Field(..., ge=0)

    warehouse: str = Field(..., min_length=2, max_length=100)

    product_id: int


class InventoryCreate(InventoryBase):
    pass


class InventoryUpdate(BaseModel):

    quantity: int | None = None

    warehouse: str | None = None


class InventoryResponse(InventoryBase):

    id: int

    model_config = {
        "from_attributes": True
    }