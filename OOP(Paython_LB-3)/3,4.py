import hashlib
import pytest


class Password:
    """Secure password storage using SHA-256 hashing."""

    def __init__(self, raw_password: str) -> None:
        """Initialize and hash initial password."""
        self._hash = ""
        self.set(raw_password)

    def set(self, new_password: str) -> None:
        """Validate length (>= 8) and store SHA-256 hash."""
        if len(new_password) < 8:
            raise ValueError("Password must be at least 8 characters long.")
        self._hash = hashlib.sha256(new_password.encode()).hexdigest()

    def check(self, candidate: str) -> bool:
        """Verify candidate password against stored hash."""
        return hashlib.sha256(candidate.encode()).hexdigest() == self._hash


def test_password() -> None:
    """Test valid hashing, boundary length 8, and short password error."""
    pwd = Password("12345678")
    assert pwd.check("12345678") is True
    assert pwd.check("wrong") is False

    with pytest.raises(ValueError):
        pwd.set("1234567")


if __name__ == "__main__":
    pwd = Password("secret123")
    print("Check 'secret123':", pwd.check("secret123"))
    print("Check 'wrong':", pwd.check("wrong"))
    test_password()

