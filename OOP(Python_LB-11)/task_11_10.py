from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class User:
    email: str
    password: str


class Validator(ABC):
    @abstractmethod
    def validate(self, user: User) -> None: ...


class EmailValidator(Validator):
    def validate(self, user: User) -> None:
        if "@" not in user.email or "." not in user.email.split("@")[-1]:
            raise ValueError("Invalid email")


class PasswordLengthValidator(Validator):
    def __init__(self, min_len: int = 8) -> None:
        self.min_len = min_len

    def validate(self, user: User) -> None:
        if len(user.password) < self.min_len:
            raise ValueError("Password too short")


class UserRepository(ABC):
    @abstractmethod
    def exists(self, email: str) -> bool: ...

    @abstractmethod
    def save(self, user: User) -> None: ...


class Notifier(ABC):
    @abstractmethod
    def send_welcome(self, email: str) -> None: ...


class FakeUserRepo(UserRepository):
    def __init__(self) -> None:
        self.users: dict[str, User] = {}

    def exists(self, email: str) -> bool:
        return email in self.users

    def save(self, user: User) -> None:
        self.users[user.email] = user


class FakeNotifier(Notifier):
    def __init__(self) -> None:
        self.welcomed: list[str] = []

    def send_welcome(self, email: str) -> None:
        self.welcomed.append(email)


class RegistrationService:
    def __init__(
        self,
        validators: Sequence[Validator],
        repo: UserRepository,
        notifier: Notifier,
    ) -> None:
        self.validators = validators
        self.repo = repo
        self.notifier = notifier

    def register(self, user: User) -> None:
        for v in self.validators:
            v.validate(user)
        if self.repo.exists(user.email):
            raise ValueError("User already exists")
        self.repo.save(user)
        self.notifier.send_welcome(user.email)


def test_register_success() -> None:
    repo, notifier = FakeUserRepo(), FakeNotifier()
    svc = RegistrationService([EmailValidator(), PasswordLengthValidator()], repo, notifier)
    user = User("dev@example.com", "strongpass123")

    svc.register(user)
    assert repo.exists("dev@example.com")
    assert notifier.welcomed == ["dev@example.com"]


def test_open_closed_custom_validator() -> None:
    class DigitValidator(Validator):
        def validate(self, user: User) -> None:
            if not any(c.isdigit() for c in user.password):
                raise ValueError("Password needs a digit")

    svc = RegistrationService([EmailValidator(), DigitValidator()], FakeUserRepo(), FakeNotifier())
    with pytest.raises(ValueError, match="digit"):
        svc.register(User("a@b.com", "nodigits"))


def test_duplicate_and_validation_failures() -> None:
    repo, notifier = FakeUserRepo(), FakeNotifier()
    svc = RegistrationService([EmailValidator(), PasswordLengthValidator(6)], repo, notifier)

    with pytest.raises(ValueError):
        svc.register(User("bad-email", "123456"))

    svc.register(User("ok@b.com", "123456"))
    with pytest.raises(ValueError, match="exists"):
        svc.register(User("ok@b.com", "123456"))
    assert len(notifier.welcomed) == 1


if __name__ == "__main__":
    r, n = FakeUserRepo(), FakeNotifier()
    s = RegistrationService([EmailValidator(), PasswordLengthValidator()], r, n)
    s.register(User("user@domain.com", "secret123"))
    print("Registered:", list(r.users.keys()), "| Welcomed:", n.welcomed)
