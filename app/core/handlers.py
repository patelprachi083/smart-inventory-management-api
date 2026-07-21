from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    DuplicateException,
    NotFoundException,
    ValidationException,
    UnauthorizedException
)

from app.core.logger import logger


async def duplicate_exception_handler(
    request: Request,
    exc: DuplicateException
):

    logger.error(exc.message)

    return JSONResponse(

        status_code=409,

        content={

            "success": False,

            "message": exc.message

        }

    )


async def not_found_exception_handler(
    request: Request,
    exc: NotFoundException
):

    logger.error(exc.message)

    return JSONResponse(

        status_code=404,

        content={

            "success": False,

            "message": exc.message

        }

    )


async def validation_exception_handler(
    request: Request,
    exc: ValidationException
):

    logger.error(exc.message)

    return JSONResponse(

        status_code=400,

        content={

            "success": False,

            "message": exc.message

        }

    )


async def unauthorized_exception_handler(
    request: Request,
    exc: UnauthorizedException
):

    logger.error(exc.message)

    return JSONResponse(

        status_code=401,

        content={

            "success": False,

            "message": exc.message

        }

    )