from smolagents import CodeAgent
from tools.utility_tools import price_utility_checker, rating_utility_checker


def create_utility_agent(model):
    return CodeAgent(
        model=model,
        tools=[price_utility_checker, rating_utility_checker],
    )
