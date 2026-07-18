from fastapi import FastAPI

from . import models
from .database import engine
from .routers import expenses

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Expense Tracker",
    description="A simple REST API for managing personal expenses.",
    version="1.0.0",
)

app.include_router(expenses.router)


@app.get("/", tags=["General"])
def root():
    return {
        "message": "Welcome to FastAPI Expense Tracker",
        "docs": "/docs",
    }


@app.get("/health", tags=["General"])
def health_check():
    return {"status": "ok"}
