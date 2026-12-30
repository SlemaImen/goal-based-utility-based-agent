
from smolagents import CodeAgent, WebSearchTool

from prompts import MANAGER_SYSTEM_PROMPT


def create_manager_agent(
    model,
    flight_agent,
    hotel_agent,
    activity_agent,
    restaurant_agent
):
    return CodeAgent(
        model=model,

        managed_agents=[
            flight_agent,
            hotel_agent,
            activity_agent,
            restaurant_agent,
        ],

        tools=[
            WebSearchTool(),
        ],

        instructions=MANAGER_SYSTEM_PROMPT,

        max_steps=12,
    )
