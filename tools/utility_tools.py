from typing import Dict
from smolagents import tool


@tool
def price_utility_checker(price_raw: str) -> Dict:
    """
    Evaluate the utility score of a hotel based on its price per night.

    Lower prices yield higher positive scores; higher prices yield negative scores.

    Args:
        price_raw: The price string (e.g. '$95', '150', '$1,200')
    """
    try:
        if isinstance(price_raw, str):
            price = float(price_raw.replace("$", "").replace(",", "").strip())
        else:
            price = float(price_raw)
    except (ValueError, TypeError):
        price = 9999

    if price >= 250:
        price_score = -40
    elif price >= 180:
        price_score = -20
    elif price >= 150:
        price_score = 0
    elif price >= 120:
        price_score = 20
    else:
        price_score = 40

    return {"price": price, "price_utility_score": price_score}


@tool
def rating_utility_checker(hotel: Dict) -> Dict:
    """
    Evaluate the utility score of a hotel based on its star rating.

    Higher star ratings yield higher positive scores; lower ratings yield negative scores.

    Args:
        hotel: Hotel details dict containing a star/rating key (e.g. {'star rating': '5 Stars'})
    """
    stars_raw = (
        hotel.get("rating", 0)
        or hotel.get("star rating", 0)
        or hotel.get("star_rating", 0)
    )
    try:
        stars = float(str(stars_raw).strip()[0])
    except (ValueError, IndexError):
        stars = 0

    if stars == 5:
        star_score = 40
    elif stars == 4:
        star_score = 20
    elif stars == 3:
        star_score = 0
    elif stars == 2:
        star_score = -20
    else:
        star_score = -40

    return {"star_rating": stars, "rating_utility_score": star_score}
