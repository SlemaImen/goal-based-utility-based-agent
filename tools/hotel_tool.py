from smolagents import tool
from serpapi import GoogleSearch
from config import SERP_API_KEY


@tool
def search_hotel(location: str, check_in_date: str, check_out_date: str) -> dict:
    """
    Fetches the hotel details from google.

    Args:
        location: Location where you want to search for hotels
        check_in_date: Check-in date in YYYY-MM-DD format
        check_out_date: Check-out date in YYYY-MM-DD format
    """
    params = {
        "api_key": SERP_API_KEY,
        "engine": "google_hotels",
        "q": location,
        "check_in_date": check_in_date,
        "check_out_date": check_out_date,
        "currency": "EUR",
    }
    hotel_results = GoogleSearch(params).get_dict()
    return hotel_results
