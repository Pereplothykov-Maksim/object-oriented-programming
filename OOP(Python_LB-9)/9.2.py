import pytest


class AppValidationError(Exception):
    """Base validation exception."""


class ValidationError(AppValidationError):
    """Validation error tied to a specific field."""

    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def collect_errors(data: dict) -> list[ValidationError]:
    """Validate user dictionary and return all found ValidationError instances."""
    errors: list[ValidationError] = []
    name = data.get("name", "")
    if not isinstance(name, str) or not name.strip():
        errors.append(ValidationError("name", "Name cannot be empty"))

    age = data.get("age")
    if isinstance(age, bool) or not isinstance(age, int) or not (0 <= age <= 150):
        errors.append(ValidationError("age", "Age must be between 0 and 150"))

    email = data.get("email", "")
    if not isinstance(email, str) or "@" not in email:
        errors.append(ValidationError("email", "Email must contain '@'"))

    return errors


def validate_user(data: dict) -> dict:
    """Raise the first ValidationError if user data is invalid."""
    errors = collect_errors(data)
    if errors:
        raise errors[0]
    return data


if __name__ == "__main__":
    bad_user = {"name": "", "age": 200, "email": "invalid"}
    print("All errors:", [(e.field, e.message) for e in collect_errors(bad_user)])
    try:
        validate_user(bad_user)
    except ValidationError as err:
        print(f"First error -> field='{err.field}', message='{err.message}'")


def test_validate_user_normal_and_boundary():
    assert validate_user({"name": "Anna", "age": 0, "email": "a@b.ua"})["name"] == "Anna"
    assert validate_user({"name": "Max", "age": 150, "email": "m@b.ua"})["age"] == 150


def test_validate_user_first_error():
    with pytest.raises(ValidationError) as exc:
        validate_user({"name": "   ", "age": -5, "email": "no-at"})
    assert exc.value.field == "name"


def test_collect_all_errors():
    errs = collect_errors({"name": "", "age": 151, "email": "bad"})
    assert [e.field for e in errs] == ["name", "age", "email"]
