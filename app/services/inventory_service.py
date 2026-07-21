from sqlalchemy.orm import Session

from app.models.inventory import Inventory

from app.repository.inventory_repository import inventory_repository

from app.schemas.inventory import InventoryCreate


class InventoryService:

    @staticmethod
    def get_all_inventory(db: Session):

        return inventory_repository.get_all(db)

    @staticmethod
    def create_inventory(
        db: Session,
        data: InventoryCreate
    ):

        inventory = Inventory(

            quantity=data.quantity,

            warehouse=data.warehouse,

            product_id=data.product_id

        )

        inventory_repository.create(
            db,
            inventory
        )

        db.commit()

        db.refresh(inventory)

        return inventory


inventory_service = InventoryService()