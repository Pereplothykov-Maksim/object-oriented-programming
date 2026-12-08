import calendar
from statistics import median


class Stats:
    """High Cohesion: computes basic descriptive statistics for numeric sequences."""

    @staticmethod
    def mean(nums: list[float]) -> float:
        """Return arithmetic mean of numbers."""
        if not nums:
            raise ValueError("Empty sequence")
        return round(sum(nums) / len(nums), 2)

    @staticmethod
    def median_val(nums: list[float]) -> float:
        """Return median value of numbers."""
        if not nums:
            raise ValueError("Empty sequence")
        return float(median(nums))


class TextTools:
    """High Cohesion: performs string formatting and word counting utilities."""

    @staticmethod
    def slugify(text: str) -> str:
        """Convert text into a lowercase hyphen-separated slug."""
        return "-".join(text.strip().lower().split())

    @staticmethod
    def word_count(text: str) -> int:
        """Return number of whitespace-separated words."""
        return len(text.split())


class Calendar:
    """High Cohesion: provides Gregorian calendar date queries."""

    @staticmethod
    def is_leap(year: int) -> bool:
        """Return True if the given year is a leap year."""
        return calendar.isleap(year)

    @staticmethod
    def days_in_month(year: int, month: int) -> int:
        """Return number of days in a specific month of a year."""
        return calendar.monthrange(year, month)[1]


if __name__ == "__main__":
    assert Stats.mean([10, 20, 30]) == 20.0 and Stats.median_val([1, 9, 2]) == 2.0
    assert TextTools.slugify("  Hello GRASP World ") == "hello-grasp-world"
    assert Calendar.is_leap(2024) is True and Calendar.days_in_month(2024, 2) == 29
    print("12.5 OK | Slug:", TextTools.slugify("Hello World"), "| Feb 2024:", Calendar.days_in_month(2024, 2))
