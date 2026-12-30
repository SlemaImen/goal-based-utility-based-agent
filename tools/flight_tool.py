from smolagents import tool
from serpapi import GoogleSearch
from config import SERP_API_KEY


@tool
def search_flights(origin: str, destination: str, date: str, trip_type: int, return_date: str = None) -> dict:
    """
    Fetches the flight details from google.

    Args:
        origin: Airport code where the flight departs from (e.g. 'TUN')
        destination: Airport code where the flight arrives (e.g. 'BRU')
        date: Departure date in YYYY-MM-DD format (e.g. '2026-10-10')
        trip_type: Type of flight — 1=Round trip, 2=One way, 3=Multi-city
        return_date: Return date in YYYY-MM-DD format, required when trip_type is 1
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
        "currency": "EUR",
    }
    if trip_type == 1:
        if not return_date:
            return {"error": "return_date is required for a round trip (trip_type=1)."}
        params["return_date"] = return_date

    results = GoogleSearch(params).get_dict()
    return results
