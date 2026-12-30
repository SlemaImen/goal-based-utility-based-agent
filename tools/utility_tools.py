"""Utility scores, from -40 to 40. Demo version: three levels per criterion."""
from typing import Dict
from smolagents import tool

from core import private_core


def level(value: float, good: float, poor: float) -> int:
    """40 up to `good`, -40 from `poor`, 0 in between. Lower values are better."""
    return 40 if value <= good else -40 if value >= poor else 0


def parse_price(price_raw) -> float:
    """Convert a price string into a numeric value."""
    try:
        if isinstance(price_raw, str):
            cleaned = (
                price_raw.replace("€", "")
                .replace("EUR", "")
                .replace("£", "")
                .replace("$", "")
                .replace(",", "")
                .strip()
            )
            return float(cleaned)

        return float(price_raw)

    except (ValueError, TypeError):
        raise ValueError("Invalid price format")


@tool
def price_utility_checker(price_raw: str) -> Dict:
    """
    Evaluate price utility.
    Lower prices receive higher scores.

    Args:
        price_raw: Price in EUR.
    """
    try:
        price = parse_price(price_raw)
    except ValueError:
        return {"status": "invalid", "message": "Invalid price"}

    if price < 0:
        return {"status": "invalid", "message": "Negative price"}

    score = level(price, good=100, poor=400)

    return {
        "price": price,
        "price_utility_score": score
    }


@tool
def rating_utility_checker(item: Dict) -> Dict:
    """
    Evaluate the quality of a hotel or restaurant.

    Args:
        item: Dictionary containing rating or star_rating.
    """
    rating_raw = (
        item.get("rating")
        or item.get("star rating")
        or item.get("star_rating")
    )

    try:
        rating = float(str(rating_raw).split()[0])
    except (ValueError, TypeError, IndexError):
        return {
            "status": "invalid",
            "message": "Rating information unavailable"
        }

    if rating < 0 or rating > 5:
        return {
            "status": "invalid",
            "message": "Rating must be between 0 and 5"
        }

    score = level(5 - rating, good=1, poor=3)

    return {
        "rating": rating,
        "rating_utility_score": score
    }


@tool
def duration_utility_checker(duration_hours: float) -> Dict:
    """
    Evaluate activity or flight duration.

    Shorter durations receive higher scores.

    Args:
        duration_hours: Duration in hours.
    """
    if duration_hours < 0:
        return {"status": "invalid"}

    score = level(duration_hours, good=3, poor=10)

    return {
        "duration_hours": duration_hours,
        "duration_utility_score": score
    }


@tool
def stops_utility_checker(stops: int) -> Dict:
    """
    Evaluate flight convenience based on the number of stops.

    Args:
        stops: Number of flight stops.
    """
    if stops < 0:
        return {"status": "invalid"}

    score = level(stops, good=0, poor=2)

    return {
        "stops": stops,
        "stops_utility_score": score
    }


@tool
def combined_utility_checker(scores: Dict) -> Dict:
    """
    Calculate the overall utility score from available criteria.

    Args:
        scores: Dictionary mapping each criterion to its numerical utility
                score, or to the full result of a utility checker tool.
                Criteria without a valid score are ignored and reported.
    """
    if not scores:
        return {"status": "invalid", "message": "No scores provided"}

    valid_scores = {}
    missing = []

    for name, value in scores.items():
        if isinstance(value, dict):
            value = next(
                (v for k, v in value.items() if k.endswith("_utility_score")),
                None
            )
        if value is None:
            missing.append(name)
        else:
            valid_scores[name] = value

    if not valid_scores:
        return {"status": "invalid", "message": "No valid scores provided"}

    values = list(valid_scores.values())

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and -40 <= value <= 40
        for value in values
    ):
        return {"status": "invalid", "message": "Invalid utility scores"}

    final_score = sum(values) / len(values)

    return {
        "individual_scores": valid_scores,
        "missing_criteria": missing,
        "final_utility_score": round(final_score, 2),
        "status": (
            "high utility" if final_score >= 20
            else "medium utility" if final_score >= 0
            else "low utility"
        )
    }


globals().update(private_core("utility_tools"))
