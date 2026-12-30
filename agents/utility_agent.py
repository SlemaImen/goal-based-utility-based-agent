
from smolagents import CodeAgent

from prompts import UTILITY_SYSTEM_PROMPT
from tools.utility_tools import (
    price_utility_checker,
    rating_utility_checker,
    duration_utility_checker,
    stops_utility_checker,
    combined_utility_checker,
)


def create_utility_agent(model):
    return CodeAgent(
        model=model,

        tools=[
            price_utility_checker,
            rating_utility_checker,
            duration_utility_checker,
            stops_utility_checker,
            combined_utility_checker,
        ],

        name="utility_agent",

        description=(
            "Evaluates and ranks flights, hotels, activities and restaurants "
            "using multiple utility criteria such as price, quality, "
            "duration and convenience."
        ),

        instructions=UTILITY_SYSTEM_PROMPT,

        max_steps=12,
    )
