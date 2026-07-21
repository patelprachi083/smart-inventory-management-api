from math import ceil

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.exceptions import DuplicateException, NotFoundException
from app.models.product import Product
from app.repository.product_repository import product_repository
from app.schemas.product import ProductCreate, ProductResponse
from app.utils.file_upload import (
    save_product_image,
    delete_image,
)

from pydantic import BaseModel

class ProductListResponse(BaseModel):
    page: int
    limit: int
    total_records: int
    total_pages: int
    items: list[ProductResponse]

    model_config = {
        "from_attributes": True
    }

class ProductService:

    def get_all_products(
        self,
        db: Session
    ):
        return product_repository.get_all(db)

    def get_product(
        self,
        db: Session,
        product_id: int
    ):
        product = product_repository.get_by_id(
            db,
            product_id
        )

        if not product:
            raise NotFoundException(
                "Product not found"
            )

        return product

    def create_product(
        self,
        db: Session,
        data: ProductCreate
    ):

        existing = (
            db.query(Product)
            .filter(Product.sku == data.sku)
            .first()
        )

        if existing:
            raise DuplicateException(
                "SKU already exists"
            )

        product = Product(
            name=data.name,
            description=data.description,
            price=data.price,
            sku=data.sku,
            status=data.status,
            category_id=data.category_id
        )

        product_repository.create(
            db,
            product
        )

        db.commit()
        db.refresh(product)

        return product

    def get_products(
        self,
        db: Session,
        search: str = None,
        category_id: int = None,
        min_price: float = None,
        max_price: float = None,
        status: bool = None,
        sort_by: str = "id",
        order: str = "asc",
        page: int = 1,
        limit: int = 10
    ):
        # logging.info(f"Search:{search}")
        
        products, total_records = product_repository.get_products(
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
        

        total_pages = (
            ceil(total_records / limit)
            if total_records
            else 1
        )

        return {
            "page": page,
            "limit": limit,
            "total_records": total_records,
            "total_pages": total_pages,
            "items": products
        }

    def upload_product_image(
        self,
        db: Session,
        product_id: int,
        image: UploadFile
    ):

        product = product_repository.get_by_id(
            db,
            product_id
        )

        if not product:
            raise NotFoundException(
                "Product not found"
            )

        # Delete old image if exists
        if product.image:
            delete_image(product.image)

        filepath = save_product_image(image)

        product.image = filepath

        product_repository.update(
            db,
            product
        )

        db.commit()
        db.refresh(product)

        return product


product_service = ProductService()