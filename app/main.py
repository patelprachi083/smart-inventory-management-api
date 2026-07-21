from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.router import api_router
from app.core.lifespan import lifespan

from app.core.exceptions import (
    DuplicateException,
    NotFoundException,
    UnauthorizedException,
    ValidationException,
)

from app.core.handlers import (
    duplicate_exception_handler,
    not_found_exception_handler,
    unauthorized_exception_handler,
    validation_exception_handler,
)

app = FastAPI(
    title="Smart Inventory Management API",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(api_router)

app.add_exception_handler(
    DuplicateException,
    duplicate_exception_handler,
)

app.add_exception_handler(
    NotFoundException,
    not_found_exception_handler,
)

app.add_exception_handler(
    ValidationException,
    validation_exception_handler,
)

app.add_exception_handler(
    UnauthorizedException,
    unauthorized_exception_handler,
)

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads",
)

@app.get("/")
def home():
    return {
        "message": "Smart Inventory API Running Successfully"
    }