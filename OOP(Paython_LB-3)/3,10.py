import pytest


class Email:
    """Email address parser with validation and read-only user/domain."""

    def __init__(self, address: str) -> None:
        """Initialize Email with validated address."""
        self.address = address

    @property
    def address(self) -> str:
        """Get full email address."""
        return self._address

    @address.setter
    def address(self, value: str) -> None:
        """Validate single '@', non-empty parts, and dot in domain."""
        if value.count("@") != 1:
            raise ValueError("Email must contain exactly one '@'.")
        user, domain = value.split("@")
        if not user or not domain or "." not in domain or domain.startswith(".") or domain.endswith("."):
            raise ValueError("Invalid email user or domain.")
        self._address = value

    @property
    def user(self) -> str:
        """Get username part (read-only)."""
        return self._address.split("@")[0]

    @property
    def domain(self) -> str:
        """Get domain part (read-only)."""
        return self._address.split("@")[1]


def test_email() -> None:
    """Test valid parsing, single-char boundary parts, and invalid formats."""
    e = Email("a@b.c")
    assert e.user == "a"
    assert e.domain == "b.c"

    with pytest.raises(ValueError):
        Email("invalid-email.com")
    with pytest.raises(ValueError):
        Email("user@domain")
    with pytest.raises(AttributeError):
        e.user = "new"


if __name__ == "__main__":
    e = Email("student@university.edu")
    print(f"Full: {e.address}, User: {e.user}, Domain: {e.domain}")
    test_email()
