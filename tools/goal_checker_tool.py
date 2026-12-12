from typing import Dict
from smolagents import tool


@tool
def goal_checker(flight: Dict, budget_goal: float, penalty_factor: float) -> Dict:
    """
    Evaluate a flight option against a budget goal.

    If the flight price is within budget, returns a positive score based on savings.
    If over budget, returns a negative penalty score.

    Args:
        flight: Flight details dict containing at least a 'price' key (e.g. '$122')
        budget_goal: Maximum budget in USD
        penalty_factor: Multiplier for penalizing over-budget flights (0.0 to 1.0)
    """
    if isinstance(flight["price"], str):
        price = float(flight["price"].replace("$", "").replace(",", ""))
    else:
        price = float(flight["price"])

    if price <= budget_goal:
        savings = budget_goal - price
        return {
            "price": price,
            "score": round(savings * (1.0 - penalty_factor), 2),
            "savings": round(savings, 2),
            "status": "within budget",
        }
    else:
        excess = price - budget_goal
        return {
            "price": price,
            "score": round(-excess * penalty_factor, 2),
            "difference": round(excess, 2),
            "status": "over budget",
        }
