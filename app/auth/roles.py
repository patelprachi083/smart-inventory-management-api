from fastapi import Depends

from app.auth.dependencies import get_current_user

from app.core.exceptions import UnauthorizedException


def admin_required(

    current_user=Depends(

        get_current_user

    )

):

    if current_user.role != "admin":

        raise UnauthorizedException(

            "Admin Access Required"

        )

    return current_user