from fastapi_services import django_setup

from decimal import Decimal

from django.contrib.auth.models import User
from fastapi import Depends, FastAPI, Query

from app.models import Expense
from fastapi_services import services
from fastapi_services.auth import get_current_user
from fastapi_services.schemas import *

app = FastAPI(title="Expense Analysis Service")


def get_my_expenses(
    month: str | None = Query(None, pattern=r"^[1-9]\d{3}-(0[1-9]|1[0-2])$"),
    user: User = Depends(get_current_user),
):
    expenses = Expense.objects.filter(user=user)
    if month:
        year, number = month.split("-")
        expenses = expenses.filter(date__year=year, date__month=number)
    return expenses

@app.get("/")
def home():
    return {"message": "FastAPI service is running. Open /docs to test it."}




@app.get("/fastapi/total", response_model=TotalOut)
def total_spending(expenses=Depends(get_my_expenses)):
    return {
        "total_spending": services.get_total(expenses),
        "expense_count": expenses.count(),
    }


@app.get("/fastapi/categories", response_model=CategoriesOut)
def category_spending(expenses=Depends(get_my_expenses)):
    return {"categories": services.get_category_totals(expenses)}


@app.get("/fastapi/highest", response_model=HighestOut)
def highest_expense(expenses=Depends(get_my_expenses)):
    return {"highest_expense": services.get_highest(expenses)}


@app.get("/fastapi/daily-average", response_model=AverageOut)
def daily_average(expenses=Depends(get_my_expenses)):
    return services.get_daily_average(expenses)


@app.get("/fastapi/top-category", response_model=TopCategoryOut)
def top_category(expenses=Depends(get_my_expenses)):
    totals = services.get_category_totals(expenses)  # biggest is first
    return {"top_category": totals[0] if totals else None}


@app.get("/fastapi/budget", response_model=BudgetOut)
def check_budget(
    amount: Decimal = Query(ge=0),  # the budget, like ?amount=5000
    expenses=Depends(get_my_expenses),
):
    total = services.get_total(expenses)
    return {
        "budget": amount,
        "total_spending": total,
        "remaining": amount - total,
        "exceeded": total > amount,
    }