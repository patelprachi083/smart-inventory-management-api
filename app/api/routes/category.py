from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.category import (
    CategoryCreate,
    CategoryResponse
)
from app.services.category_service import category_service

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.get(
    "/",
    response_model=list[CategoryResponse]
)
def get_categories(
    db: Session = Depends(get_db)
):

    return category_service.get_all_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):

    return category_service.get_category_by_id(
        db,
        category_id
    )


@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=201
)
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db)
):

    return category_service.create_category(
        db,
        data
    )