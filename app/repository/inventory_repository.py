from app.models.inventory import Inventory

from app.repository.base_repository import BaseRepository


class InventoryRepository(

    BaseRepository[Inventory]

):

    def __init__(self):

        super().__init__(Inventory)


inventory_repository = InventoryRepository()