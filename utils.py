import json


def validate_agent_response(response) -> str:
    """
    Validate the response returned by an AI agent.
    """

    if not response:
        return "Error: Agent returned an empty response."

    # Agents often return a dict or a list instead of text
    if isinstance(response, (dict, list)):
        response = json.dumps(response, ensure_ascii=False, indent=2, default=str)

    if not isinstance(response, str):
        return "Error: Invalid response format."

    if len(response.strip()) < 10:
        return "Error: Agent response is too short."

    return response.strip()