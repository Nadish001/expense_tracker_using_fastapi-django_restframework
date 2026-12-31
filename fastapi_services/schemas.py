import datetime as dt
from pydantic import BaseModel


class TotalOut(BaseModel):
    total_spending: float
    expense_count: int

class CategoryTotal(BaseModel):
    category: str
    total: float

class CategoriesOut(BaseModel):
    categories: list[CategoryTotal]

class ExpenseOut(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: dt.date
    model_config = {"from_attributes": True}

class HighestOut(BaseModel):
    highest_expense: ExpenseOut | None

class AverageOut(BaseModel):
    average_daily_spending: float
    days: int

class TopCategoryOut(BaseModel):
    top_category: CategoryTotal | None

class BudgetOut(BaseModel):
    budget: float
    total_spending: float
    remaining: float
    exceeded: bool