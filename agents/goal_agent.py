
from smolagents import CodeAgent

from tools.goal_checker_tool import goal_checker
from tools.total_budget_checker import total_budget_checker
from prompts import GOAL_CHECK_SYSTEM_PROMPT


def create_goal_agent(model):
    return CodeAgent(
        tools=[
            goal_checker,
            total_budget_checker
        ],
        model=model,
        name="goal_checker_agent",
        description=(
            "Evaluates travel options against individual budget goals "
            "and checks whether the complete trip respects the total budget. "
            "Supports flights, hotels, activities and restaurants."
        ),
        instructions=GOAL_CHECK_SYSTEM_PROMPT,
        max_steps=8,
    )
