# FastAPI Heroes API

REST API built with FastAPI and SQLModel that demonstrates CRUD operations,
database relationships, and clean backend architecture.

This project was developed as part of a backend specialization course
and reflects real-world backend development practices.

## Features

- CRUD operations for Heroes
- CRUD operations for Teams
- One-to-many relationship (Team → Heroes)
- SQLite database integration
- Dependency Injection with FastAPI
- Clean and scalable project structure
- Automatic API documentation with Swagger UI

## Tech Stack

- Python
- FastAPI
- SQLModel
- SQLAlchemy
- SQLite
- Uvicorn

## Project Structure

fastapi_heroes_api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       ├── __init__.py
│       ├── heroes.py
│       └── teams.py
├── requirements.txt
├── .gitignore
└── README.md

## How to Run the Project Locally

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/fastapi-heroes-api.git  
cd fastapi-heroes-api

2. Create and activate a virtual environment

python -m venv .venv

Windows:  
.venv\Scripts\activate

Linux / macOS:  
source .venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Run the application

uvicorn app.main:app --reload

## API Documentation

Once the server is running, you can access:

Swagger UI:  
http://127.0.0.1:8000/docs

ReDoc:  
http://127.0.0.1:8000/redoc

## Example Endpoints

GET /heroes  
POST /heroes  
GET /heroes/{id}  
PATCH /heroes/{id}  
DELETE /heroes/{id}  

POST /teams  
GET /teams/{id}  
DELETE /teams/{id}  

## Purpose of the Project

This project was created to practice and demonstrate backend API development
with FastAPI, database modeling with SQLModel, and clean code organization.

It is intended as a portfolio project for junior backend developer roles.

## Author

Alejandro Rodriguez
Junior Backend Developer  
Python | FastAPI | SQLModel | 

GitHub: https://github.com/Cheri49
