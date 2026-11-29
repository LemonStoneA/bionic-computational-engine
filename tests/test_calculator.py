"""
Tests for calculator module.
"""

import pytest
from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulo,
)


class TestAdd:
    """Tests for add function."""

    def test_add_positive_numbers(self):
        """Test adding positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 20) == 30
        assert add(0, 0) == 0

    def test_add_negative_numbers(self):
        """Test adding negative numbers."""
        assert add(-1, -1) == -2
        assert add(-5, -5) == -10
        assert add(-10, 10) == 0

    def test_add_mixed_numbers(self):
        """Test adding mixed positive and negative numbers."""
        assert add(-5, 5) == 0
        assert add(-3, 7) == 4
        assert add(3, -7) == -4

    def test_add_floats(self):
        """Test adding floating point numbers."""
        assert add(1.5, 2.5) == 4.0
        assert add(0.1, 0.2) == pytest.approx(0.3, rel=1e-10)

    def test_add_large_numbers(self):
        """Test adding large numbers."""
        assert add(10**10, 10**10) == 2 * 10**10
        assert add(-10**10, 10**10) == 0


class TestSubtract:
    """Tests for subtract function."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        assert subtract(5, 3) == 2
        assert subtract(10, 5) == 5
        assert subtract(7, 7) == 0

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers."""
        assert subtract(-5, -3) == -2
        assert subtract(-3, -5) == 2
        assert subtract(-5, 5) == -10

    def test_subtract_mixed_numbers(self):
        """Test subtracting mixed numbers."""
        assert subtract(0, 5) == -5
        assert subtract(5, 0) == 5
        assert subtract(-5, 0) == -5


class TestMultiply:
    """Tests for multiply function."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        assert multiply(2, 3) == 6
        assert multiply(4, 5) == 20
        assert multiply(1, 100) == 100

    def test_multiply_negative_numbers(self):
        """Test multiplying negative numbers."""
        assert multiply(-2, 3) == -6
        assert multiply(-2, -3) == 6
        assert multiply(-4, -5) == 20

    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        assert multiply(0, 5) == 0
        assert multiply(5, 0) == 0
        assert multiply(0, 0) == 0

    def test_multiply_floats(self):
        """Test multiplying floating point numbers."""
        assert multiply(2.5, 2) == 5.0
        assert multiply(0.5, 0.5) == 0.25


class TestDivide:
    """Tests for divide function."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        assert divide(10, 2) == 5.0
        assert divide(100, 10) == 10.0
        assert divide(7, 2) == 3.5

    def test_divide_negative_numbers(self):
        """Test dividing negative numbers."""
        assert divide(-10, 2) == -5.0
        assert divide(10, -2) == -5.0
        assert divide(-10, -2) == 5.0

    def test_divide_by_zero(self):
        """Test dividing by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(0, 0)

    def test_divide_floats(self):
        """Test dividing floating point numbers."""
        assert divide(7.0, 2.0) == 3.5
        assert divide(1.0, 3.0) == pytest.approx(0.3333333333333333)

    def test_divide_large_numbers(self):
        """Test dividing large numbers."""
        assert divide(10**10, 10**5) == 10**5
        assert divide(10**10, 10**10) == 1.0


class TestPower:
    """Tests for power function."""

    def test_power_positive_exponent(self):
        """Test raising to positive power."""
        assert power(2, 3) == 8
        assert power(3, 2) == 9
        assert power(5, 0) == 1

    def test_power_negative_exponent(self):
        """Test raising to negative power."""
        assert power(2, -1) == pytest.approx(0.5)
        assert power(2, -2) == pytest.approx(0.25)
        assert power(10, -1) == pytest.approx(0.1)

    def test_power_negative_base(self):
        """Test raising negative base to power."""
        assert power(-2, 2) == 4
        assert power(-2, 3) == -8
        assert power(-2, 4) == 16

    def test_power_float_base(self):
        """Test raising float base to power."""
        assert power(2.5, 2) == 6.25
        assert power(0.5, 2) == 0.25


class TestModulo:
    """Tests for modulo function."""

    def test_modulo_positive_numbers(self):
        """Test modulo with positive numbers."""
        assert modulo(10, 3) == 1
        assert modulo(7, 2) == 1
        assert modulo(8, 4) == 0

    def test_modulo_negative_numbers(self):
        """Test modulo with negative numbers."""
        assert modulo(-10, 3) == 2
        assert modulo(10, -3) == -2
        assert modulo(-10, -3) == -1

    def test_modulo_by_zero(self):
        """Test modulo by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            modulo(10, 0)
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            modulo(0, 0)

    def test_modulo_floats(self):
        """Test modulo with floating point numbers."""
        assert modulo(7.5, 2.5) == 0.0
        assert modulo(10.0, 3.0) == pytest.approx(1.0)