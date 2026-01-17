---Steps to run this projct---

# Address Book API

A FastAPI-based Address Book application that allows users to create, update, delete, and retrieve addresses.
It also supports searching addresses within a given distance using latitude and longitude.

## Features
- CRUD operations for addresses
- Distance-based address search (Haversine formula)
- SQLite database
- FastAPI Swagger documentation
- Pytest test coverage

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pytest

## Setup Instructions

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn src.main:app --reload --host 127.0.0.1 --port 5000

## Open swagger UI

http://127.0.0.1:5000/docs



