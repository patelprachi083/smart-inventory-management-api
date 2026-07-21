from app.models.category import Category

from app.repository.base_repository import BaseRepository


class CategoryRepository(

    BaseRepository[Category]

):

    def __init__(self):

        super().__init__(Category)


category_repository = CategoryRepository()