"""
Date parser module with intentional bug for testing.
This module parses dates from various formats.

BUG: The parse_date function has a bug - it doesn't handle timezone-aware datetimes
correctly and may fail with certain date formats.
"""

from datetime import datetime, timezone, timedelta
import re


def _validate_date_components(year: int, month: int, day: int, 
                              hour: int = 0, minute: int = 0, second: int = 0) -> None:
    """Validate date and time components."""
    if not (1 <= month <= 12):
        raise ValueError(f"Invalid month: {month}")
    if not (1 <= day <= 31):
        raise ValueError(f"Invalid day: {day}")
    if not (0 <= hour <= 23):
        raise ValueError(f"Invalid hour: {hour}")
    if not (0 <= minute <= 59):
        raise ValueError(f"Invalid minute: {minute}")
    if not (0 <= second <= 59):
        raise ValueError(f"Invalid second: {second}")
    
    # Check day is valid for the month
    if month in [1, 3, 5, 7, 8, 10, 12]:
        max_day = 31
    elif month in [4, 6, 9, 11]:
        max_day = 30
    else:  # February
        # Leap year check
        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
        max_day = 29 if is_leap else 28
    
    if day > max_day:
        raise ValueError(f"Invalid day: {day} for month {month}")


def parse_date(date_string: str) -> datetime:
    """
    Parse a date string into a datetime object.
    
    Supported formats:
    - YYYY-MM-DD HH:MM:SS
    - YYYY/MM/DD HH:MM:SS
    - DD.MM.YYYY HH:MM:SS
    
    Args:
        date_string: Date string to parse
        
    Returns:
        datetime object
        
    Raises:
        ValueError: If the date string is invalid
    """
    # BUG: This regex doesn't handle timezone-aware strings correctly
    # and doesn't validate the date components properly
    
    patterns = [
        (r'^(\d{4})-(\d{2})-(\d{2}) (\d{2}):(\d{2}):(\d{2})$', '%Y-%m-%d %H:%M:%S'),
        (r'^(\d{4})/(\d{2})/(\d{2}) (\d{2}):(\d{2}):(\d{2})$', '%Y/%m/%d %H:%M:%S'),
        (r'^(\d{2})\.(\d{2})\.(\d{4}) (\d{2}):(\d{2}):(\d{2})$', '%d.%m.%Y %H:%M:%S'),
    ]
    
    for pattern, fmt in patterns:
        if re.match(pattern, date_string):
            try:
                dt = datetime.strptime(date_string, fmt)
                # Validate date components
                _validate_date_components(dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second)
                return dt
            except ValueError:
                raise
    
    raise ValueError(f"Invalid date format: {date_string}")


def parse_date_with_timezone(date_string: str) -> datetime:
    """
    Parse a date string with timezone information.
    
    FIXED: This function now properly handles timezone offsets.
    """
    # Handle 'Z' suffix (UTC)
    if date_string.endswith('Z'):
        try:
            return datetime.fromisoformat(date_string.replace('Z', '+00:00'))
        except ValueError:
            raise ValueError(f"Invalid timezone format: {date_string}")
    
    # Handle timezone offset (+HH:MM or -HH:MM)
    if re.search(r'[+-]\d{2}:\d{2}$', date_string):
        try:
            return datetime.fromisoformat(date_string)
        except ValueError:
            raise ValueError(f"Invalid timezone offset: {date_string}")
    
    # Handle plain date string (no timezone)
    return parse_date(date_string)


def format_date(dt: datetime) -> str:
    """Format datetime to string."""
    # Handle timezone-aware datetime
    if dt.tzinfo is not None:
        # Convert to UTC for consistent formatting
        dt_utc = dt.astimezone(timezone.utc)
        return dt_utc.strftime('%Y-%m-%d %H:%M:%S')
    return dt.strftime('%Y-%m-%d %H:%M:%S')