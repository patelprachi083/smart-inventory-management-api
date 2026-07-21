from sqlalchemy import Boolean
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy import Column, String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Product(BaseModel):

    __tablename__ = "products"

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        String(500)
    )

    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    sku: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )

    status: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id")
    )

    category = relationship(
        "Category",
        back_populates="products"
    )

    inventory = relationship(
        "Inventory",
        back_populates="product",
        uselist=False
    )
    barcode = mapped_column(
    String(50),
    unique=True
    )

    brand = mapped_column(
        String(100)
    )

    weight = mapped_column(
        Float
    )
    image = Column(
        String(255),
        nullable=True
    )