from sqlalchemy import asc, desc
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.product import Product

class ProductRepository:

    def create(
        self,
        db: Session,
        product: Product
    ) -> Product:
        """
        Create a new product.
        """
        db.add(product)
        return product

    def get_all(
        self,
        db: Session
    ):
        """
        Get all products.
        """
        return (
            db.query(Product)
            .all()
        )

    def get_by_id(
        self,
        db: Session,
        product_id: int
    ):
        """
        Get product by ID.
        """
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    def get_by_sku(
        self,
        db: Session,
        sku: str
    ):
        """
        Get product by SKU.
        """
        return (
            db.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    def update(
        self,
        db: Session,
        product: Product
    ) -> Product:
        """
        Update product.
        """
        db.add(product)
        return product

    def delete(
        self,
        db: Session,
        product: Product
    ):
        """
        Delete product.
        """
        db.delete(product)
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
        """
        Search, Filter, Sort and Paginate Products.
        """
        
        query = db.query(Product)

        # ---------------- Search ----------------

        if search:
            query = query.filter(
                or_(
                    Product.name.ilike(f"%{search}%"),
                    Product.brand.ilike(f"%{search}%"),
                    Product.description.ilike(f"%{search}%"),
                    Product.sku.ilike(f"%{search}%")
                )
            )
        # ---------------- Category ----------------

        if category_id is not None:
            query = query.filter(
                Product.category_id == category_id
            )

        # ---------------- Price ----------------

        if min_price is not None:
            query = query.filter(
                Product.price >= min_price
            )

        if max_price is not None:
            query = query.filter(
                Product.price <= max_price
            )

        # ---------------- Status ----------------

        if status is not None:
            query = query.filter(
                Product.status == status
            )

        # ---------------- Sorting ----------------

        allowed_columns = {
            "id": Product.id,
            "name": Product.name,
            "price": Product.price,
            "created_at": Product.created_at
        }

        sort_column = allowed_columns.get(
            sort_by,
            Product.id
        )

        if order.lower() == "desc":
            query = query.order_by(
                desc(sort_column)
            )
        else:
            query = query.order_by(
                asc(sort_column)
            )

        # ---------------- Total Records ----------------

        total_records = query.count()

        # ---------------- Pagination ----------------

        offset = (page - 1) * limit

        products = (
            query
            .offset(offset)
            .limit(limit)
            .all()
        )

        return products, total_records


product_repository = ProductRepository()