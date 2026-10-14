
from datetime import date as DateCheck

class Date:
    """Represents a date."""

    def __init__(self, year, month, day):
        """Initializes a valid date."""
        DateCheck(year, month, day)
        self.year, self.month, self.day = year, month, day

    @classmethod
    def from_string(cls, value):
        """Creates date from YYYY-MM-DD."""
        return cls(*map(int, value.split("-")))

    @staticmethod
    def is_leap(year):
        """Checks leap year."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self):
        """Returns days in the month."""
        days = [31, 29 if self.is_leap(self.year) else 28,
                31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        return days[self.month - 1]

d1, d2, d3 = Date(2024, 2, 1), Date.from_string("2025-02-10"), Date(2024, 12, 1)
print(d1.days_in_month())
print(d2.days_in_month())
print(d3.days_in_month())

assert d1.days_in_month() == 29
assert d2.days_in_month() == 28
assert Date.is_leap(2000)
