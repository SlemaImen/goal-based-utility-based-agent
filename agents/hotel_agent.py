from smolagents import CodeAgent
from tools.hotel_tool import search_hotel
from prompts import HOTEL_SYSTEM_PROMPT


def create_hotel_agent(model):
    return CodeAgent(
        tools=[search_hotel],
        model=model,
        name="hotel_agent",
        description="Searches for hotels in the desired drop location of the flight.",
        instructions=HOTEL_SYSTEM_PROMPT,
    )
