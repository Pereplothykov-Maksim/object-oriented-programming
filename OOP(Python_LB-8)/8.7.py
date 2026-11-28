from abc import ABC, abstractmethod
import pytest


class Transport(ABC):
    """Abstract message transport interface."""

    @abstractmethod
    def send(self, recipient: str, message: str) -> None:
        """Send message to recipient."""


class SmtpTransport(Transport):
    """Real SMTP email transport."""

    def __init__(self, host: str):
        self.host = host

    def send(self, recipient: str, message: str) -> None:
        if not recipient:
            raise ValueError("Recipient required")
        print(f"[SMTP {self.host}] To {recipient}: {message}")


class FakeTransport(Transport):
    """Fake transport for testing that records sent messages."""

    def __init__(self):
        self._sent: list[tuple[str, str]] = []

    def send(self, recipient: str, message: str) -> None:
        self._sent.append((recipient, message))

    @property
    def sent(self) -> tuple[tuple[str, str], ...]:
        return tuple(self._sent)


class Notifier:
    """Notification service using aggregation (injected Transport dependency)."""

    def __init__(self, transport: Transport):
        self._transport = transport

    def notify(self, user: str, text: str) -> None:
        if not text:
            raise ValueError("Message text cannot be empty")
        self._transport.send(user, text)


if __name__ == "__main__":
    smtp = SmtpTransport("smtp.example.com")
    notifier = Notifier(smtp)
    notifier.notify("alice@example.com", "Your report is ready!")


def test_notifier_with_fake_transport():
    fake = FakeTransport()
    notifier = Notifier(fake)
    notifier.notify("bob", "Welcome!")
    assert fake.sent == (("bob", "Welcome!"),)


def test_notifier_multiple_messages():
    fake = FakeTransport()
    notifier = Notifier(fake)
    notifier.notify("u1", "Msg 1")
    notifier.notify("u2", "Msg 2")
    assert len(fake.sent) == 2


def test_notifier_invalid_input():
    fake = FakeTransport()
    with pytest.raises(ValueError):
        Notifier(fake).notify("bob", "")
    with pytest.raises(ValueError):
        SmtpTransport("localhost").send("", "Hello")
