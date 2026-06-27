"""Модуль с математическими операциями."""


def add(x: float, y: float) -> float:
    """Return sum of two numbers."""
    return x + y


def subtract(x: float, y: float) -> float:
    """Return difference of two numbers."""
    return x - y


def multiply(x: float, y: float) -> float:
    """Return product of two numbers."""
    return x * y


def divide(x: float, y: float) -> float:
    """Return quotient of two numbers.

    Raises:
        ValueError: If y is zero.
    """
    if y == 0:
        raise ValueError("Division by zero is not allowed")
    return x / y