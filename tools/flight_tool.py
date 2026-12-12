from smolagents import tool
from serpapi import GoogleSearch
from config import SERP_API_KEY


@tool
def search_flights(origin: str, destination: str, date: str, trip_type: int) -> str:
    """
    Fetches the flight details from google.

    Args:
        origin: Airport code where the flight departs from (e.g. 'CDG')
        destination: Airport code where the flight arrives (e.g. 'FRA')
        date: Departure date in YYYY-MM-DD format (e.g. '2025-10-10')
        trip_type: Type of flight — 1=Round trip, 2=One way, 3=Multi-city
    """
    params = {
        "api_key": SERP_API_KEY,
        "engine": "google_flights",
        "hl": "en",
        "gl": "us",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": date,
        "type": trip_type,
        "currency": "USD",
    }
    results = GoogleSearch(params).get_dict()
    return results
