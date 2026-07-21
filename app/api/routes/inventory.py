from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.inventory import (
    InventoryCreate,
    InventoryResponse
)
from app.services.inventory_service import inventory_service

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.get(
    "/",
    response_model=list[InventoryResponse]
)
def get_inventory(
    db: Session = Depends(get_db)
):

    return inventory_service.get_all_inventory(db)


@router.post(
    "/",
    response_model=InventoryResponse,
    status_code=201
)
def create_inventory(
    data: InventoryCreate,
    db: Session = Depends(get_db)
):

    return inventory_service.create_inventory(
        db,
        data
    )