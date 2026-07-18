# FastAPI Expense Tracker

A beginner-friendly backend REST API for managing personal expenses. The project demonstrates Python backend development with FastAPI, SQLAlchemy, SQLite/PostgreSQL, validation, CRUD operations, tests, and Docker.

## Features

- Create an expense
- List all expenses
- Filter expenses by category
- Get a single expense by ID
- Update an expense
- Delete an expense
- View total number and total amount of expenses
- Automatic Swagger documentation
- Input validation with Pydantic
- SQLite by default and PostgreSQL support
- API tests with pytest
- Docker and Docker Compose support

## Technologies

- Python 3.12
- FastAPI
- SQLAlchemy 2
- Pydantic 2
- SQLite / PostgreSQL
- Uvicorn
- Pytest
- Docker

## Project structure

```text
fastapi-expense-tracker/
├── app/
│   ├── routers/
│   │   └── expenses.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   └── test_api.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-expense-tracker.git
cd fastapi-expense-tracker
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the API

```bash
uvicorn app.main:app --reload
```

Open:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Example request

Create an expense:

```http
POST /expenses/
Content-Type: application/json
```

```json
{
  "title": "Groceries",
  "amount": 45.80,
  "category": "Food",
  "expense_date": "2026-07-18",
  "description": "Weekly shopping"
}
```

Example response:

```json
{
  "title": "Groceries",
  "amount": 45.8,
  "category": "Food",
  "expense_date": "2026-07-18",
  "description": "Weekly shopping",
  "id": 1
}
```

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/expenses/` | Create an expense |
| GET | `/expenses/` | List expenses |
| GET | `/expenses/?category=Food` | Filter by category |
| GET | `/expenses/summary` | Expense summary |
| GET | `/expenses/{id}` | Get one expense |
| PATCH | `/expenses/{id}` | Update an expense |
| DELETE | `/expenses/{id}` | Delete an expense |

## Run tests

```bash
pytest
```

## Run with Docker and PostgreSQL

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000/docs`.

## What I learned

- Building REST APIs with FastAPI
- Organizing a backend project into modules
- CRUD operations with SQLAlchemy
- Validating request data with Pydantic
- Working with SQLite and PostgreSQL
- Writing automated API tests
- Running an application with Docker
- Using Git and GitHub for version control

## Future improvements

- User registration and JWT authentication
- Expense budgets
- Monthly reports
- Pagination metadata
- Database migrations with Alembic
- Frontend client

## Author

**Alexander Krumov**

- GitHub: https://github.com/kuvsitiwe
- LinkedIn: https://www.linkedin.com/in/александър-крумов-508162405/
