from smolagents import CodeAgent
from tools.flight_tool import search_flights
from prompts import FLIGHT_SYSTEM_PROMPT


def create_flight_agent(model):
    return CodeAgent(
        tools=[search_flights],
        model=model,
        name="flight_agent",
        description="Searches for flight details between two locations for a given date.",
        instructions=FLIGHT_SYSTEM_PROMPT,
    )
