from smolagents import CodeAgent
from tools.goal_checker_tool import goal_checker
from prompts import GOAL_CHECK_SYSTEM_PROMPT


def create_goal_agent(model):
    return CodeAgent(
        tools=[goal_checker],
        model=model,
        name="goal_checker_agent",
        description="Evaluate flights against a budget goal and return penalty scores.",
        instructions=GOAL_CHECK_SYSTEM_PROMPT,
    )
