from smolagents import CodeAgent
from tools.restaurants_tool import search_restaurants
from prompts import RESTAURANT_SYSTEM_PROMPT


def create_restaurant_agent(model):
    return CodeAgent(
        tools=[search_restaurants],
        model=model,
        name="restaurant_agent",
        description="Searches for restaurants, cuisines, prices and ratings at a given location.",
        instructions=RESTAURANT_SYSTEM_PROMPT,
        max_steps=5,
    )