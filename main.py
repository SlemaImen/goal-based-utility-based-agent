"""
Enhance-Your-Escape: Goal and Utility-Based Decision Making

A travel agent system using smolagents that:
1. Searches flights and hotels via SerpAPI (Manager Agent)
2. Evaluates flights against a budget goal (Goal-Based Agent)
3. Scores hotels by price and star rating (Utility-Based Agent)
"""

from config import get_model
from agents import (
    create_flight_agent,
    create_hotel_agent,
    create_manager_agent,
    create_goal_agent,
    create_utility_agent,
)


def run_travel_search(model):
    """Step 1: Search for flights and hotels using the manager agent."""
    flight_agent = create_flight_agent(model)
    hotel_agent = create_hotel_agent(model)
    manager_agent = create_manager_agent(model, flight_agent, hotel_agent)

    task = """
    Find me 2 flight options from Paris (Paris Charles de Gaulle Airport - CDG) to Germany (Frankfurt Airport - FRA) that depart within the next 2 days: one being the cheapest available flight and the other the most expensive flight.
    For each flight, please provide details including airline, departure time, arrival time, duration, number of stops, and price.
    Also, find accommodation options for a 2-day stay in Germany near the arrival airport.
    Please provide options for luxurious 5-star hotels within 15 km of the airport, including hotel name, star rating, price per night, distance from the airport, and available amenities.
    """

    print("=" * 60)
    print("STEP 1: Searching flights and hotels...")
    print("=" * 60)
    result = manager_agent.run(task)
    print("\n--- Manager Agent Result ---")
    print(result)
    return result


def run_goal_evaluation(model, result):
    """Step 2: Evaluate flights against a budget using the goal-based agent."""
    goal_agent = create_goal_agent(model)

    budget = 200
    penalty = 0.1

    evaluation_task = f"""
    Your task is to check if the below provided flight details are within the budget or not and return the penalty scores accordingly.
    The budget for the flights is {budget} and the penalty is {penalty} for going above the budget.
    Here are the Results: {result}
    """

    print("\n" + "=" * 60)
    print(f"STEP 2: Goal-Based Evaluation (budget=${budget}, penalty={penalty})")
    print("=" * 60)
    goal_response = goal_agent.run(evaluation_task)
    print("\n--- Goal-Based Agent Result ---")
    print(goal_response)
    return goal_response


def run_utility_evaluation(model, result):
    """Step 3: Score hotels by price and star rating using the utility-based agent."""
    utility_agent = create_utility_agent(model)

    evaluation_task = f"""
    1. Compute the utility score based on the star ratings for all the hotels provided below separately.
    2. Compute the utility score based on the Price of hotels separately.
    3. Combine the result and show me, also provide the step-by-step reasoning for the same.
    Here are the results to evaluate:
    {result}
    """

    print("\n" + "=" * 60)
    print("STEP 3: Utility-Based Evaluation (price + star rating)")
    print("=" * 60)
    utility_response = utility_agent.run(evaluation_task)
    print("\n--- Utility-Based Agent Result ---")
    if isinstance(utility_response, dict):
        for item in utility_response.items():
            print(item)
            print("- - -")
    else:
        print(utility_response)
    return utility_response


def main():
    model = get_model()

    result = run_travel_search(model)
    goal_response = run_goal_evaluation(model, result)
    utility_response = run_utility_evaluation(model, result)

    print("\n" + "=" * 60)
    print("ALL EVALUATIONS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
