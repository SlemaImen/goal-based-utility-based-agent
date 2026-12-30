
"""
Enhance-Your-Escape: Multi-Agent Goal and Utility-Based Travel Planning

Travel planning system using smolagents.

1. Searches flights, hotels, activities and restaurants.
2. Evaluates individual and total travel budgets.
3. Scores travel options using multiple utility criteria.
"""
from datetime import date, timedelta

from utils import validate_agent_response
from config import get_model

from agents import (
    create_flight_agent,
    create_hotel_agent,
    create_manager_agent,
    create_goal_agent,
    create_utility_agent,
    create_activity_agent,
    create_restaurant_agent,
)


# ============================================================
# STEP 1: TRAVEL SEARCH
# ============================================================

def run_travel_search(model):
    """
    Search flights, hotels, activities and restaurants
    using the Manager Agent.
    """

    flight_agent = create_flight_agent(model)
    hotel_agent = create_hotel_agent(model)
    activity_agent = create_activity_agent(model)
    restaurant_agent = create_restaurant_agent(model)

    manager_agent = create_manager_agent(
        model,
        flight_agent,
        hotel_agent,
        activity_agent,
        restaurant_agent
    )

    departure_date = date.today() + timedelta(days=30)
    return_date = departure_date + timedelta(days=2)

    task = f"""
    Plan a complete 2-day trip from Paris (CDG)
    to Frankfurt, Germany (FRA).

    DATES (YYYY-MM-DD):
       - Departure and hotel check-in: {departure_date}
       - Return and hotel check-out: {return_date}

    1. FLIGHTS:
       - Find 2 flight options.
       - Include airline, price, duration and stops.

    2. HOTELS:
       - Find luxury 5-star hotels.
       - Maximum distance: 15 km from Frankfurt Airport.
       - Include price per night, rating and amenities.
       - Specify the total price for 2 nights when available.

    3. ACTIVITIES:
       - Find interesting activities in Frankfurt.
       - Include name, description, location, price and duration.

    4. RESTAURANTS:
       - Find restaurants in Frankfurt.
       - Include name, cuisine, location, price and rating.

    IMPORTANT:
       - Organize results into four sections.
       - Do not invent prices, ratings or availability.
       - Clearly identify missing information.
       - Use EUR as the preferred currency.
       - Distinguish estimated prices from confirmed prices.
    """

    print("\n" + "=" * 60)
    print("STEP 1: TRAVEL SEARCH")
    print("=" * 60)

    result = manager_agent.run(task)

    result = validate_agent_response(result)

    print("\n--- Manager Agent Results ---")
    print(result)

    return result


# ============================================================
# STEP 2: GOAL-BASED EVALUATION
# ============================================================

def run_goal_evaluation(model, result):
    """
    Evaluate individual travel expenses and the overall trip budget.
    """

    goal_agent = create_goal_agent(model)

    flight_budget = 200
    hotel_budget = 300
    activity_budget = 100
    restaurant_budget = 100

    total_budget = 700
    penalty = 0.1

    evaluation_task = f"""
    You are evaluating a complete travel plan.

    Here are the travel search results:

    {result}

    INDIVIDUAL BUDGET CONSTRAINTS:

    - Flight budget: {flight_budget} EUR
    - Hotel budget: {hotel_budget} EUR (total stay)
    - Activities budget: {activity_budget} EUR (total)
    - Restaurants budget: {restaurant_budget} EUR (total)

    TOTAL TRAVEL BUDGET:
    {total_budget} EUR

    PENALTY FACTOR:
    {penalty}

    YOUR TASK:

    1. Extract the available prices for each travel category.

    2. Use goal_checker to evaluate individual expenses:
       - Flights
       - Hotels
       - Activities
       - Restaurants

    3. Use total_budget_checker to calculate the total
       travel cost and remaining budget.

    4. Identify expenses exceeding their individual budgets.

    5. Determine whether the complete trip respects
       the total budget of {total_budget} EUR.

    IMPORTANT:
    - Do not invent missing prices.
    - Do not count unselected alternatives as expenses.
    - Use total hotel cost, not price per night.
    - Distinguish missing information from zero cost.
    - If prices are unavailable, explain that the total
      budget cannot be fully verified.

    Return a structured evaluation with individual results
    and the final total budget status.
    """

    print("\n" + "=" * 60)
    print("STEP 2: GOAL-BASED BUDGET EVALUATION")
    print("=" * 60)

    goal_response = goal_agent.run(evaluation_task)

    goal_response = validate_agent_response(goal_response)

    print("\n--- Goal-Based Evaluation ---")
    print(goal_response)

    return goal_response


# ============================================================
# STEP 3: UTILITY-BASED EVALUATION
# ============================================================

def run_utility_evaluation(model, result):
    """
    Evaluate and rank travel options using multiple utility criteria.
    """

    utility_agent = create_utility_agent(model)

    evaluation_task = f"""
    Evaluate the following travel options using
    Multi-Criteria Utility-Based Decision Making.

    TRAVEL SEARCH RESULTS:

    {result}

    EVALUATION CRITERIA:

    1. FLIGHTS:
       - Price utility.
       - Duration utility.
       - Number of stops utility.

    2. HOTELS:
       - Price utility.
       - Star rating utility.

    3. ACTIVITIES:
       - Price utility.
       - Duration utility.

    4. RESTAURANTS:
       - Price utility.
       - Customer rating utility.

    INSTRUCTIONS:

    - Evaluate each available option separately.
    - Use the corresponding utility tools.
    - Combine the available scores using
      combined_utility_checker.
    - Do not invent missing information.
    - Do not assign arbitrary scores to missing criteria.
    - Explain the scores and ranking.
    - Rank the options from highest to lowest utility.
    - Keep the four categories separate.

    IMPORTANT:
    Utility measures preference and quality.
    Budget constraints are evaluated separately
    by the Goal-Based Agent.

    Return a structured report for all four categories.
    """

    print("\n" + "=" * 60)
    print("STEP 3: MULTI-CRITERIA UTILITY EVALUATION")
    print("=" * 60)

    utility_response = utility_agent.run(evaluation_task)

    utility_response = validate_agent_response(utility_response)

    print("\n--- Utility-Based Evaluation ---")
    print(utility_response)

    return utility_response


# ============================================================
# MAIN WORKFLOW
# ============================================================

def main():

    model = get_model()

    # Step 1: Search all travel options
    result = run_travel_search(model)

    # Step 2: Evaluate budget constraints
    goal_response = run_goal_evaluation(model, result)

    # Step 3: Evaluate utility and rank options
    utility_response = run_utility_evaluation(model, result)

    print("\n" + "=" * 60)
    print("ALL TRAVEL EVALUATIONS COMPLETED")
    print("=" * 60)

    print("\n1. TRAVEL SEARCH:")
    print(result)

    print("\n2. GOAL-BASED RESULTS:")
    print(goal_response)

    print("\n3. UTILITY-BASED RESULTS:")
    print(utility_response)


if __name__ == "__main__":
    main()
