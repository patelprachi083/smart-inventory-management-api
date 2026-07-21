from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Inventory(BaseModel):

    __tablename__ = "inventory"

    quantity: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    warehouse: Mapped[str] = mapped_column(
        String(100)
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        unique=True
    )

    product = relationship(
        "Product",
        back_populates="inventory"
    )