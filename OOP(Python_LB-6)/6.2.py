from abc import ABC, abstractmethod
import pytest

class Notifier(ABC):
    """Abstract notifier."""
    @abstractmethod
    def send(self, to: str, text: str) -> str: """Send notification."""

class EmailNotifier(Notifier):
    """Email sender."""
    def send(self, to: str, text: str) -> str:
        if not to: raise ValueError("Empty recipient")
        return f"Email({to}): {text}"

class SmsNotifier(Notifier):
    """SMS sender (20 chars limit)."""
    def send(self, to: str, text: str) -> str:
        if not to: raise ValueError("Empty recipient")
        return f"SMS({to}): {text[:20]}"

class PushNotifier(Notifier):
    """Push sender."""
    def send(self, to: str, text: str) -> str:
        if not to: raise ValueError("Empty recipient")
        return f"Push({to}): {text}"

def broadcast(notifiers: list[Notifier], to: str, text: str) -> list[str]:
    """Send message to all notifiers."""
    return [n.send(to, text) for n in notifiers]

if __name__ == "__main__":
    print(broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()], "u1", "Hello world! Long text here."))

def test_broadcast_normal():
    assert broadcast([EmailNotifier(), SmsNotifier()], "u1", "A" * 25) == [f"Email(u1): {'A'*25}", f"SMS(u1): {'A'*20}"]

def test_broadcast_empty():
    assert broadcast([], "u1", "hi") == []

def test_notifier_invalid():
    with pytest.raises(ValueError): SmsNotifier().send("", "hi")
