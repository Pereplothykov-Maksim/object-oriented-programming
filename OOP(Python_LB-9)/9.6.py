from contextlib import contextmanager
import pytest


class ResourceError(Exception):
    """Base error for resource management."""


class Resource:
    """Context manager class tracking open/close lifecycle."""

    def __init__(self, name: str, log: list[str]):
        if not name:
            raise ResourceError("Resource name cannot be empty")
        self.name = name
        self.log = log
        self.closed = False

    def __enter__(self) -> "Resource":
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        self.closed = True
        self.log.append(f"close:{self.name}")
        return False


@contextmanager
def opened(name: str, log: list[str]):
    """Generator-based context manager for resources."""
    res = Resource(name, log)
    res.__enter__()
    try:
        yield res
    finally:
        if not res.closed:
            res.__exit__(None, None, None)


if __name__ == "__main__":
    events: list[str] = []
    with opened("outer", events), opened("inner", events):
        events.append("work")
    print("Lifecycle log:", events)


def test_nested_closing_order():
    events: list[str] = []
    with Resource("A", events), opened("B", events):
        events.append("use")
    assert events == ["open:A", "open:B", "use", "close:B", "close:A"]


def test_closes_on_exception():
    events: list[str] = []
    with pytest.raises(RuntimeError):
        with opened("db", events):
            events.append("query")
            raise RuntimeError("boom")
    assert events == ["open:db", "query", "close:db"]


def test_empty_resource_name():
    with pytest.raises(ResourceError):
        Resource("", [])
