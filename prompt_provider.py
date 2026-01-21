def get_calculator_system_prompt() -> str:
    """
    Retrieve the system prompt for the calculator agent.
    Args:
        None
    Returns:
        The system prompt string for the calculator agent.
    """
    with open("prompt.txt") as f:
        system_prompt = f.read()
    return system_prompt