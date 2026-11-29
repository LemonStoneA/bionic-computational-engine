"""
Tests for date_parser module using unittest.
"""

import unittest
from datetime import datetime, timezone
import sys
import os

# Add sandbox_s01 to path
sys.path.insert(0, os.path.join(os.getcwd(), 'sandbox_s01'))

from date_parser import parse_date, parse_date_with_timezone, format_date


class TestParseDate(unittest.TestCase):
    """Tests for parse_date function."""

    def test_parse_iso_format(self):
        """Test parsing ISO format (YYYY-MM-DD HH:MM:SS)."""
        result = parse_date("2024-01-15 10:30:00")
        self.assertEqual(result.year, 2024)
        self.assertEqual(result.month, 1)
        self.assertEqual(result.day, 15)
        self.assertEqual(result.hour, 10)
        self.assertEqual(result.minute, 30)
        self.assertEqual(result.second, 0)

    def test_parse_slash_format(self):
        """Test parsing slash format (YYYY/MM/DD HH:MM:SS)."""
        result = parse_date("2024/01/15 10:30:00")
        self.assertEqual(result.year, 2024)
        self.assertEqual(result.month, 1)
        self.assertEqual(result.day, 15)

    def test_parse_dot_format(self):
        """Test parsing dot format (DD.MM.YYYY HH:MM:SS)."""
        result = parse_date("15.01.2024 10:30:00")
        self.assertEqual(result.year, 2024)
        self.assertEqual(result.month, 1)
        self.assertEqual(result.day, 15)

    def test_parse_invalid_format(self):
        """Test that invalid format raises ValueError."""
        with self.assertRaises(ValueError):
            parse_date("invalid date")

    def test_parse_invalid_date_values(self):
        """Test that invalid date values raise ValueError."""
        # BUG: This test should fail because the current implementation
        # doesn't validate date components (e.g., month=13)
        with self.assertRaises(ValueError):
            parse_date("2024-13-45 10:30:00")


class TestParseDateWithTimezone(unittest.TestCase):
    """Tests for parse_date_with_timezone function."""

    def test_parse_utc(self):
        """Test parsing UTC timezone."""
        result = parse_date_with_timezone("2024-01-15T10:30:00Z")
        self.assertIsNotNone(result.tzinfo)

    def test_parse_with_offset(self):
        """Test parsing timezone offset."""
        result = parse_date_with_timezone("2024-01-15T10:30:00+02:00")
        self.assertIsNotNone(result.tzinfo)


class TestFormatDate(unittest.TestCase):
    """Tests for format_date function."""

    def test_format_datetime(self):
        """Test formatting datetime."""
        dt = datetime(2024, 1, 15, 10, 30, 0)
        result = format_date(dt)
        self.assertEqual(result, "2024-01-15 10:30:00")

    def test_format_with_timezone(self):
        """Test formatting datetime with timezone."""
        dt = datetime(2024, 1, 15, 10, 30, 0, tzinfo=timezone.utc)
        result = format_date(dt)
        # BUG: This test should fail because format_date doesn't handle timezone
        self.assertEqual(result, "2024-01-15 10:30:00")


if __name__ == "__main__":
    unittest.main(verbosity=2)