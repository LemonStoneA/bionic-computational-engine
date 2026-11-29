"""
Calculator module with basic arithmetic operations.
"""

from typing import Union


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Add two numbers.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Sum of a and b
    
    Examples:
        >>> add(2, 3)
        5
        >>> add(-1, 1)
        0
    """
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Subtract b from a.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Difference of a and b
    
    Examples:
        >>> subtract(5, 3)
        2
        >>> subtract(3, 5)
        -2
    """
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
    
    Returns:
        Product of a and b
    
    Examples:
        >>> multiply(3, 4)
        12
        >>> multiply(-2, 5)
        -10
    """
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> float:
    """Divide a by b.
    
    Args:
        a: Dividend
        b: Divisor
    
    Returns:
        Quotient of a divided by b
    
    Raises:
        ValueError: If b is zero
    
    Examples:
        >>> divide(10, 2)
        5.0
        >>> divide(10, 0)
        Traceback (most recent call last):
            ...
        ValueError: Cannot divide by zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
    """Raise base to the power of exponent.
    
    Args:
        base: Base number
        exponent: Exponent
    
    Returns:
        base raised to the power of exponent
    
    Examples:
        >>> power(2, 3)
        8
        >>> power(2, -1)
        0.5
    """
    return base ** exponent


def modulo(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Return the remainder of division.
    
    Args:
        a: Dividend
        b: Divisor
    
    Returns:
        Remainder of a divided by b
    
    Raises:
        ValueError: If b is zero
    
    Examples:
        >>> modulo(10, 3)
        1
        >>> modulo(10, 0)
        Traceback (most recent call last):
            ...
        ValueError: Cannot divide by zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b