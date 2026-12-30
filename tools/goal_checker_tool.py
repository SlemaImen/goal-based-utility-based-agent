"""Budget check of one option. Demo version: the score is the difference with the budget."""
from typing import Dict
from smolagents import tool

from core import private_core
from tools.utility_tools import parse_price


@tool
def goal_checker(
    item: Dict,
    budget_goal: float,
    penalty_factor: float,
    category: str = "flight"
) -> Dict:
    """
    Evaluate a travel option against a budget goal.

    Args:
        item: Travel option dictionary containing a price.
        budget_goal: Maximum allowed budget in EUR.
        penalty_factor: Penalty multiplier (0.0 to 1.0). Not used by the demo version.
        category: flight, hotel, activity or restaurant.
    """
    try:
        price = parse_price(item.get("price"))
    except ValueError:
        return {"category": category, "status": "invalid", "message": "Missing or invalid price."}

    if price < 0 or budget_goal < 0:
        return {"category": category, "status": "invalid", "message": "Price and budget must be non-negative."}

    return {
        "category": category,
        "price": price,
        "budget": budget_goal,
        "score": round(budget_goal - price, 2),
        "status": "within budget" if price <= budget_goal else "over budget"
    }


globals().update(private_core("goal_checker_tool"))
