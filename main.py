from langchain.agents import create_agent
from llm import init_openai_model
from prompt_provider import get_calculator_system_prompt
from tools import add, subtract, multiply, divide

def _create_calculator_agent():
    """
    Create an agent to be used in calculator operations.
    Args:
        None
    Returns:
        An agent configured with calculator tools.
    """
    model = init_openai_model()
    system_prompt = get_calculator_system_prompt()
    agent = create_agent(
        model,
        tools=[add, multiply, subtract, divide],
        system_prompt=system_prompt,
    )
    return agent

def _prepare_user_query(query: str) -> dict[str, list[dict]]:
    """
    Prepare the user query in the required format.
    Args:
        query: The user's calculation query.
    Returns:
        A dictionary formatted for the agent input contains the user query.
    """
    user_role_query = {
        "messages": [
            {"role": "user", "content": f'{query}'}
        ]
    }
    return user_role_query

def _display_result(result: dict):
    """
    Display the result from the agent.
    Args:
        result: The result dictionary from the agent invocation.
    Returns:
        None
    """
    print("(NOKIA Calculator):", result["messages"][-1].content)

def _get_user_input() -> str:
    """
    Get user input for calculation query.
    Args:
        None
    Returns:
        The user's calculation query as a string.
    """
    return input("Enter your calculation query: ")


if __name__ == "__main__":
    agent = _create_calculator_agent()

    while True:
        user_input = _get_user_input()
        user_role_query = _prepare_user_query(user_input)
        result = agent.invoke(user_role_query)
        _display_result(result)


