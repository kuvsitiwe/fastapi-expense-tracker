import os

os.environ["DATABASE_URL"] = "sqlite:///./test_expenses.db"

from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app

client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def teardown_module():
    Base.metadata.drop_all(bind=engine)
    if os.path.exists("test_expenses.db"):
        os.remove("test_expenses.db")


def test_create_and_get_expense():
    payload = {
        "title": "Coffee",
        "amount": 4.5,
        "category": "Food",
        "expense_date": "2026-07-18",
        "description": "Morning coffee",
    }

    create_response = client.post("/expenses/", json=payload)
    assert create_response.status_code == 201
    assert create_response.json()["title"] == "Coffee"

    list_response = client.get("/expenses/")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


def test_update_delete_and_summary():
    payload = {
        "title": "Bus ticket",
        "amount": 2.0,
        "category": "Transport",
        "expense_date": "2026-07-18",
    }
    created = client.post("/expenses/", json=payload).json()
    expense_id = created["id"]

    update_response = client.patch(f"/expenses/{expense_id}", json={"amount": 2.5})
    assert update_response.status_code == 200
    assert update_response.json()["amount"] == 2.5

    summary_response = client.get("/expenses/summary")
    assert summary_response.status_code == 200
    assert summary_response.json() == {"total_expenses": 1, "total_amount": 2.5}

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204
