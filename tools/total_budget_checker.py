from typing import Dict
from smolagents import tool


@tool
def total_budget_checker(
    expenses: Dict,
    total_budget: float
) -> Dict:
    """
    Evaluate the total travel expenses against the user's
    overall travel budget.

    Args:
        expenses: Dictionary containing flight, hotel,
                  activities and restaurant costs.
                  Use None or omit a category when its cost is unknown.
        total_budget: Maximum budget for the entire trip.
    """

    categories = [
        "flight",
        "hotel",
        "activities",
        "restaurants"
    ]

    total_cost = 0.0
    breakdown = {}
    missing = []

    for category in categories:
        raw_amount = expenses.get(category)

        if raw_amount is None:
            missing.append(category)
            breakdown[category] = None
            continue

        try:
            amount = float(raw_amount)
        except (ValueError, TypeError):
            return {
                "status": "invalid",
                "message": f"Invalid expense for {category}."
            }

        if amount < 0:
            return {
                "status": "invalid",
                "message": f"Negative expense for {category}."
            }

        breakdown[category] = round(amount, 2)
        total_cost += amount

    remaining_budget = total_budget - total_cost

    if remaining_budget < 0:
        status = "over budget"
    elif missing:
        status = "cannot be verified"
    else:
        status = "within budget"

    return {
        "total_budget": round(total_budget, 2),
        "total_cost": round(total_cost, 2),
        "remaining_budget": round(remaining_budget, 2),
        "breakdown": breakdown,
        "missing_categories": missing,
        "status": status
    }
