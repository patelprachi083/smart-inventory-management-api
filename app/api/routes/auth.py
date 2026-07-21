from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.auth import (
    LoginRequest,
    TokenResponse
)

from app.services.user_service import user_service

from app.auth.password import verify_password

from app.auth.jwt import create_access_token

from app.core.exceptions import UnauthorizedException

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = user_service.get_user_by_email(
        db,
        form_data.username
    )

    if not user:
        raise UnauthorizedException(
            "Invalid email or password"
        )

    if not verify_password(
        form_data.password,
        user.password
    ):
        raise UnauthorizedException(
            "Invalid email or password"
        )

    token = create_access_token(
        {
            "sub": str(user.id),
            "email": user.email,
            "role": user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }