from sqlalchemy import func, select
from sqlalchemy.orm import Session

from . import models, schemas


def create_expense(db: Session, expense: schemas.ExpenseCreate) -> models.Expense:
    db_expense = models.Expense(**expense.model_dump())
    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)
    return db_expense


def get_expenses(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    category: str | None = None,
) -> list[models.Expense]:
    statement = select(models.Expense)
    if category:
        statement = statement.where(models.Expense.category.ilike(category))
    statement = statement.order_by(models.Expense.expense_date.desc()).offset(skip).limit(limit)
    return list(db.scalars(statement).all())


def get_expense(db: Session, expense_id: int) -> models.Expense | None:
    return db.get(models.Expense, expense_id)


def update_expense(
    db: Session,
    db_expense: models.Expense,
    expense: schemas.ExpenseUpdate,
) -> models.Expense:
    for field, value in expense.model_dump(exclude_unset=True).items():
        setattr(db_expense, field, value)
    db.commit()
    db.refresh(db_expense)
    return db_expense


def delete_expense(db: Session, db_expense: models.Expense) -> None:
    db.delete(db_expense)
    db.commit()


def get_summary(db: Session) -> schemas.ExpenseSummary:
    statement = select(
        func.count(models.Expense.id),
        func.coalesce(func.sum(models.Expense.amount), 0.0),
    )
    count, total = db.execute(statement).one()
    return schemas.ExpenseSummary(total_expenses=count, total_amount=round(float(total), 2))
