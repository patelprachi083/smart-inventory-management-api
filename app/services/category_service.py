from sqlalchemy.orm import Session

from app.models.category import Category
from app.repository.category_repository import category_repository
from app.schemas.category import CategoryCreate
from app.core.exceptions import DuplicateException
from app.core.exceptions import NotFoundException


class CategoryService:

    @staticmethod
    def get_all_categories(db: Session):

        return category_repository.get_all(db)

    @staticmethod
    def get_category_by_id(db: Session, category_id: int):

        category = category_repository.get_by_id(
            db,
            category_id
        )

        if not category:
            raise NotFoundException("Category not found")

        return category

    @staticmethod
    def create_category(
        db: Session,
        data: CategoryCreate
    ):

        existing = db.query(Category).filter(
            Category.name == data.name
        ).first()

        if existing:
            raise DuplicateException(
                "Category already exists"
            )

        category = Category(

            name=data.name,

            description=data.description

        )

        category_repository.create(
            db,
            category
        )

        db.commit()

        db.refresh(category)

        return category


category_service = CategoryService()