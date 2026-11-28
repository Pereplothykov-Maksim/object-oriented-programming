from abc import ABC, abstractmethod
import io, pytest

class Logger(ABC):
    """Abstract logger interface."""
    @abstractmethod
    def log(self, level: str, msg: str) -> None: """Write log message."""

class ListLogger(Logger):
    """Stores log entries in a list."""
    def __init__(self): self.entries: list[str] = []
    def log(self, level: str, msg: str) -> None: self.entries.append(f"[{level}] {msg}")

class StreamLogger(Logger):
    """Writes log entries to a text stream."""
    def __init__(self, stream: io.TextIOBase): self.stream = stream
    def log(self, level: str, msg: str) -> None: self.stream.write(f"[{level}] {msg}\n")

class NullLogger(Logger):
    """Ignores all log messages."""
    def log(self, level: str, msg: str) -> None: pass

class OrderService:
    """Order processor depending only on Logger abstraction."""
    def __init__(self, logger: Logger): self.logger = logger
    def place_order(self, item: str, qty: int) -> bool:
        if qty <= 0:
            self.logger.log("ERROR", f"Invalid quantity for {item}: {qty}")
            return False
        self.logger.log("INFO", f"Order placed: {item} x{qty}")
        return True

if __name__ == "__main__":
    buf = io.StringIO()
    for log_impl in [ListLogger(), StreamLogger(buf), NullLogger()]:
        svc = OrderService(log_impl)
        svc.place_order("Laptop", 2)
        svc.place_order("Phone", 0)
    print("Stream output:\n" + buf.getvalue().strip())

def test_order_service_list_logger():
    logger = ListLogger()
    svc = OrderService(logger)
    assert svc.place_order("Book", 1) is True
    assert svc.place_order("Book", -1) is False
    assert logger.entries == ["[INFO] Order placed: Book x1", "[ERROR] Invalid quantity for Book: -1"]

def test_stream_and_null_logger():
    buf = io.StringIO()
    OrderService(StreamLogger(buf)).place_order("Pen", 3)
    assert "[INFO] Order placed: Pen x3" in buf.getvalue()
    assert OrderService(NullLogger()).place_order("Pen", 3) is True

def test_logger_abstract():
    with pytest.raises(TypeError):
        Logger()  # type: ignore
