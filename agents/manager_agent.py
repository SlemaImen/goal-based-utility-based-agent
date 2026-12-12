from smolagents import CodeAgent, WebSearchTool


def create_manager_agent(model, flight_agent, hotel_agent):
    return CodeAgent(
        model=model,
        managed_agents=[flight_agent, hotel_agent],
        tools=[WebSearchTool()],
    )
