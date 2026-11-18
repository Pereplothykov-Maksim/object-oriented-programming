from functools import total_ordering
import unittest


@total_ordering
class Version:
    """Semantic version compared by numeric components (e.g., 1.2.10 > 1.2.9)."""

    def __init__(self, version_str: str) -> None:
        """Parse and validate dot-separated non-negative integers."""
        if not isinstance(version_str, str) or not version_str.strip():
            raise ValueError("Version must be a non-empty string.")
        parts = version_str.strip().split(".")
        if any(not p.isdigit() for p in parts):
            raise ValueError("Version components must be non-negative integers.")
        self._parts = tuple(int(p) for p in parts)

    def __str__(self) -> str:
        """Format version as dot-separated string."""
        return ".".join(str(p) for p in self._parts)

    def __repr__(self) -> str:
        """Return unambiguous representation."""
        return f"Version({str(self)!r})"

    def __eq__(self, other: object) -> bool:
        """Check numeric version equality."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._parts == other._parts

    def __lt__(self, other: object) -> bool:
        """Compare versions component-wise."""
        if not isinstance(other, Version):
            return NotImplemented
        return self._parts < other._parts

    def __hash__(self) -> int:
        """Return hash of version tuple."""
        return hash(self._parts)


class TestVersion(unittest.TestCase):
    """Unit tests for Version."""

    def test_comparison_and_sorting(self) -> None:
        """Test numeric comparison (1.2.10 > 1.2.9) and sorted()."""
        v1, v2, v3 = Version("1.2.10"), Version("1.2.9"), Version("1.10.0")
        self.assertGreater(v1, v2)
        self.assertEqual([str(v) for v in sorted([v1, v2, v3])], ["1.2.9", "1.2.10", "1.10.0"])

    def test_zero_and_hash_boundary(self) -> None:
        """Test 0.0.0 version and set/dict hashing."""
        v = Version("0.0.0")
        self.assertEqual(str(v), "0.0.0")
        self.assertIn(Version("0.0.0"), {v})

    def test_invalid_version(self) -> None:
        """Test ValueError on malformed version strings."""
        with self.assertRaises(ValueError):
            Version("1.2.beta")
        with self.assertRaises(ValueError):
            Version("1.-2.0")


if __name__ == "__main__":
    versions = [Version("1.2.10"), Version("1.2.9"), Version("1.0.0")]
    print("Sorted:", [str(v) for v in sorted(versions)])
    unittest.main()
