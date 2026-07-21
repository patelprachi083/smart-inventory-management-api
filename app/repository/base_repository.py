from typing import Any, Generic, Type, TypeVar

from sqlalchemy.orm import Session

from app.models.base import BaseModel


ModelType = TypeVar("ModelType", bound=BaseModel)


class BaseRepository(Generic[ModelType]):

    def __init__(self, model: Type[ModelType]):

        self.model = model

    def get_all(self, db: Session):

        return db.query(self.model).all()

    def get_by_id(self, db: Session, item_id: int):

        return db.query(self.model).filter(

            self.model.id == item_id

        ).first()

    def create(self, db: Session, obj: ModelType):

        db.add(obj)

        return obj

    def delete(self, db: Session, obj: ModelType):

        db.delete(obj)

    def update(self, db: Session):

        pass