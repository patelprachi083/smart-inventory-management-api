from sqlalchemy.orm import Session

from app.models.user import User

from app.repository.user_repository import user_repository

from app.schemas.user import UserCreate

from app.core.exceptions import DuplicateException

from app.auth.password import hash_password


class UserService:

    @staticmethod
    def create_user(
        db: Session,
        data: UserCreate
    ):

        existing = user_repository.get_by_email(
            db,
            data.email
        )

        if existing:

            raise DuplicateException(

                "Email already registered"

            )
        
        user = User(

            name=data.name,

            email=data.email,

            password= hash_password (data.password),

            role=data.role

        )

        user_repository.create(
            db,
            user
        )

        db.commit()

        db.refresh(user)

        return user

    @staticmethod
    def get_user_by_email(
        db: Session,
        email: str
    ):

        return user_repository.get_by_email(
            db,
            email
        )


user_service = UserService()