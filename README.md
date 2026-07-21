# Smart Inventory & Product Management API

A production-ready REST API built with FastAPI for managing inventory, categories, products, users, authentication, and stock operations.

---

## Features

- JWT Authentication
- Role Based Access Control
- User Management
- Category Management
- Product Management
- Inventory Management
- Product Image Upload
- Search
- Sorting
- Pagination
- Price Filtering
- Logging
- Exception Handling
- Alembic Migration
- Swagger Documentation
- Unit Testing

---

## Tech Stack

- Python 3.14
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT
- Pytest

---

## Project Structure

smart-inventory-api/
├── app/
├── alembic/
├── uploads/
├── tests/
├── logs/
├── requirements.txt
└── README.md

---

## Installation

git clone <repo>

cd smart-inventory-api

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

---

## Run

uvicorn app.main:app --reload

---

## Swagger

http://127.0.0.1:8000/docs

---

## License

MIT