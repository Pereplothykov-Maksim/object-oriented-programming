from functools import total_ordering
import unittest


@total_ordering
class Time:
    """Normalized time duration (HH:MM:SS)."""

    def __init__(self, h: int = 0, m: int = 0, s: int = 0) -> None:
        if any(type(v) is not int for v in (h, m, s)) or (tot := h * 3600 + m * 60 + s) < 0:
            raise ValueError("Time components must be ints with total >= 0.")
        self._tot = tot
        self.h, rem = divmod(tot, 3600)
        self.m, self.s = divmod(rem, 60)

    def __str__(self) -> str: return f"{self.h:02d}:{self.m:02d}:{self.s:02d}"
    def __repr__(self) -> str: return f"Time({self.h}, {self.m}, {self.s})"
    def __hash__(self) -> int: return hash(self._tot)

    def __add__(self, o: object) -> "Time":
        return Time(0, 0, self._tot + o._tot) if isinstance(o, Time) else NotImplemented

    def __sub__(self, o: object) -> "Time":
        if not isinstance(o, Time): return NotImplemented
        if self._tot < o._tot: raise ValueError("Negative resulting time.")
        return Time(0, 0, self._tot - o._tot)

    def __eq__(self, o: object) -> bool: return self._tot == o._tot if isinstance(o, Time) else NotImplemented
    def __lt__(self, o: object) -> bool: return self._tot < o._tot if isinstance(o, Time) else NotImplemented


class TestTime(unittest.TestCase):
    def test_ops(self) -> None:
        t1, t2 = Time(1, 59, 65), Time(0, 30, 0)
        self.assertEqual(str(t1), "02:00:05")
        self.assertEqual(t1 + t2, Time(2, 30, 5))
        self.assertEqual(len({t1, Time(2, 0, 5)}), 1)

    def test_boundary(self) -> None:
        t = Time(0, 5, 0)
        self.assertEqual(str(t - t), "00:00:00")

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError): Time(-1, 0, 0)
        with self.assertRaises(ValueError): _ = Time(0, 1, 0) - Time(0, 2, 0)


if __name__ == "__main__":
    print(f"Normalized: {Time(1, 75, 90)}")
    unittest.main()
