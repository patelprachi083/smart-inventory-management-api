from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.auth.dependencies import get_current_user
from app.auth.roles import admin_required
from typing import Optional
from fastapi import UploadFile, File

from fastapi import Query

from app.core.database import get_db
from app.schemas.product import (
    ProductCreate,
    ProductResponse
)
from app.services.product_service import product_service

from app.schemas.product import ProductListResponse
router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get(
    "/",
    response_model=ProductListResponse
)
def get_products(

    search: Optional[str] = Query(None),

    category_id: Optional[int] = Query(None),

    min_price: Optional[float] = Query(None),

    max_price: Optional[float] = Query(None),

    status: Optional[bool] = Query(None),

    sort_by: str = Query("id"),

    order: str = Query("asc"),

    page: int = Query(1, ge=1),

    limit: int = Query(10, ge=1, le=100),

    db: Session = Depends(get_db),

    current_user=Depends(get_current_user)

):
    return product_service.get_products(
        db=db,
        search=search,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        status=status,
        sort_by=sort_by,
        order=order,
        page=page,
        limit=limit
    )


@router.get(
    "/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return product_service.get_product(
        db,
        product_id
    )


@router.post(
    "/",
    response_model=ProductResponse,
    status_code=201
)
def create_product(
    data: ProductCreate,
    current_user=Depends(
    
            admin_required
    
        ),
    db: Session = Depends(get_db)
):

    return product_service.create_product(
        db,
        data
    )

@router.post("/{product_id}/image")
def upload_product_image(

    product_id: int,

    image: UploadFile = File(...),

    db: Session = Depends(get_db),

    current_user=Depends(get_current_user)

):

    product = product_service.upload_product_image(

        db,

        product_id,

        image

    )

    return {

        "success": True,

        "message": "Image uploaded successfully",

        "data": product

    }