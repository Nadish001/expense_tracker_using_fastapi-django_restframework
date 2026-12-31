from django.db.models import Max, Min, Sum


def get_total(expenses):
    return expenses.aggregate(total=Sum("amount"))["total"] or 0


def get_category_totals(expenses) -> list[dict]:
    return list(
        expenses.values("category")
        .annotate(total=Sum("amount"))
        .order_by("-total", "category")
    )


def get_highest(expenses):
    return expenses.order_by("-amount", "-date").first()


def get_daily_average(expenses) -> dict:
    dates = expenses.aggregate(first=Min("date"), last=Max("date"))
    if dates["first"] is None:
        return {"average_daily_spending": 0, "days": 0}
    days = (dates["last"] - dates["first"]).days + 1  # count both ends
    return {
        "average_daily_spending": round(get_total(expenses) / days, 2),
        "days": days,
    }