
from smolagents import tool
from serpapi import GoogleSearch
import os


@tool
def search_activities(destination: str, activity_type: str = "tourist attractions", limit: int = 10) -> str:
    """
    Search for tourist activities and places in a destination.

    Args:
        destination: City or destination name (e.g. "Tunis, Tunisia").
        activity_type: Type of activity (e.g. museums, beaches,
                       hiking, historical sites, sightseeing).
        limit: Maximum number of activities to return.

    Returns:
        A list of activities with their names, ratings,
        addresses and Google Maps links.
    """

    params = {
        "api_key": os.environ["SERP_API_KEY"],
        "engine": "google_maps",
        "type": "search",
        "q": f"{activity_type} in {destination}",
        "hl": "en",
        "gl": "be"
    }

    results = GoogleSearch(params).get_dict()

    if "error" in results:
        return f"Search error: {results['error']}"

    activities = results.get("local_results", [])

    if not activities:
        return f"No activities found in {destination}."

    formatted_results = []

    for activity in activities[:limit]:
        formatted_results.append({
            "name": activity.get("title"),
            "rating": activity.get("rating"),
            "reviews": activity.get("reviews"),
            "address": activity.get("address"),
            "description": activity.get("description"),
            "website": activity.get("website"),
            "google_maps_link": activity.get("links", {}).get("maps")
        })

    return str(formatted_results)

