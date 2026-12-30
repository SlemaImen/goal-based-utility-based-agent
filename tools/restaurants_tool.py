
from smolagents import tool
from serpapi import GoogleSearch
import os


@tool
def search_restaurants(destination: str, cuisine: str = "Italian", limit: int = 10) -> str:
    """
    Search for restaurants in a destination.

    Args:
        destination: City or destination name (e.g. "Tunis, Tunisia").
        cuisine: Type of cuisine (e.g. Italian, Chinese, Mexican).
        limit: Maximum number of restaurants to return.
        
    Returns:
        A list of restaurants with their names, ratings, and other details.
    """

    params = {
        "api_key": os.environ["SERP_API_KEY"],
        "engine": "google_maps",
        "type": "search",
        "q": f"{cuisine} restaurants in {destination}",
        "hl": "en",
        "gl": "be"
    }

    results = GoogleSearch(params).get_dict()

    if "error" in results:
        return f"Search error: {results['error']}"

    restaurants = results.get("local_results", [])

    if not restaurants:
        return f"No restaurants found in {destination}."

    formatted_results = []

    for restaurant in restaurants[:limit]:
        formatted_results.append({
            "name": restaurant.get("title"),
            "rating": restaurant.get("rating"),
            "reviews": restaurant.get("reviews"),
            "address": restaurant.get("address"),
            "description": restaurant.get("description"),
            "website": restaurant.get("website"),
            "google_maps_link": restaurant.get("links", {}).get("maps")
        })

    return str(formatted_results)