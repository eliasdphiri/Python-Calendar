"""Print a month calendar in the terminal.

Usage:
    python my_calendar.py              current month
    python my_calendar.py 2024 2       February 2024
"""
import calendar
import sys
from datetime import date


def month_text(yy, mm):
    """Return the calendar for month mm of year yy as text."""
    if not 1 <= mm <= 12:
        raise ValueError("month must be between 1 and 12")
    if not 1 <= yy <= 9999:
        raise ValueError("year must be between 1 and 9999")
    return calendar.month(yy, mm)


def main(argv):
    today = date.today()
    yy, mm = today.year, today.month  # default: the current month
    if len(argv) == 2:
        try:
            yy, mm = int(argv[0]), int(argv[1])
        except ValueError:
            print("Year and month must be whole numbers.")
            return 2
    elif argv:
        print("Usage: python my_calendar.py [year month]")
        return 2

    try:
        # display the calendar
        print(month_text(yy, mm))
    except ValueError as error:
        print(f"Invalid date: {error}.")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
