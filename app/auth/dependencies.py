from fastapi import Depends

from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.auth.jwt import verify_access_token

from app.repository.user_repository import user_repository

from app.core.exceptions import UnauthorizedException

oauth2_scheme = OAuth2PasswordBearer(

    tokenUrl="/auth/login"

)


def get_current_user(

    token: str = Depends(

        oauth2_scheme

    ),

    db: Session = Depends(

        get_db

    )

):

    payload = verify_access_token(

        token

    )

    if payload is None:

        raise UnauthorizedException(

            "Invalid Token"

        )

    email = payload.get(

        "email"

    )

    user = user_repository.get_by_email(

        db,

        email

    )

    if not user:

        raise UnauthorizedException(

            "User Not Found"

        )

    return user