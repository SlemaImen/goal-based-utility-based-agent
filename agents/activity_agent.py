from smolagents import CodeAgent
from tools.activities_tool import search_activities
from prompts import ACTIVITY_SYSTEM_PROMPT


def create_activity_agent(model):
    return CodeAgent(
        tools=[search_activities],
        model=model,
        name="activity_agent",
        description="Searches for tourist activities and attractions at a given location.",
        instructions=ACTIVITY_SYSTEM_PROMPT,
        max_steps=5,
    )