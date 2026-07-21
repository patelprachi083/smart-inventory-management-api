"""
Database Configuration
----------------------

This module is responsible for:

1. Creating the SQLAlchemy Database URL
2. Creating Engine
3. Creating Session Factory
4. Providing Database Dependency
"""

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


# ======================================================
# Database URL
# ======================================================

DATABASE_URL = URL.create(
    drivername="postgresql",
    username=settings.DATABASE_USER,
    password=settings.DATABASE_PASSWORD,
    host=settings.DATABASE_HOST,
    port=int(settings.DATABASE_PORT),
    database=settings.DATABASE_NAME,
)


# ======================================================
# SQLAlchemy Engine
# ======================================================

engine = create_engine(
    DATABASE_URL,
    echo=False,             # True only while debugging SQL queries
    future=True,
    pool_pre_ping=True,     # Automatically reconnects dead DB connections
    pool_size=10,           # Maximum permanent DB connections
    max_overflow=20         # Extra temporary DB connections
)


# ======================================================
# Session Factory
# ======================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    future=True
)


# ======================================================
# Dependency
# ======================================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()