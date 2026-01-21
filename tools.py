from langchain.tools import tool

@tool
def add(a: float, b: float) -> float:
    """
    This tool adds two numbers together and returns the result.
    Args:
        a: The first number.
        b: The second number.
    Returns:
        The sum of the two numbers.
    """
    return a + b

@tool
def subtract(a: float, b: float) -> float:
    """
    This tool subtracts the second number from the first and returns the result.
    Args:
        a: The first number.
        b: The second number.
    Returns:
        The difference of the two numbers.
    """
    return a - b

@tool
def multiply(a: float, b: float) -> float:
    """
    This tool multiplies two numbers together and returns the result.
    Args:
        a: The first number.
        b: The second number.
    Returns:
        The product of the two numbers.
    """
    return a * b

@tool
def divide(a: float, b: float) -> float:
    """
    This tool divides the first number by the second and returns the result.
    Args:
        a: The first number.
        b: The second number.
    Returns:
        The quotient of the two numbers.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b