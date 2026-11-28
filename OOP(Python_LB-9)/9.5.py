import copy
import pytest


class DatabaseError(Exception):
    """Base database exception."""


class Database:
    """Simple in-memory key-value database."""

    def __init__(self, initial: dict | None = None):
        self.data: dict = dict(initial) if initial else {}


class Transaction:
    """Context manager providing atomic rollback on exception."""

    def __init__(self, db: Database):
        self.db = db
        self._snapshot: dict = {}

    def __enter__(self) -> Database:
        self._snapshot = copy.deepcopy(self.db.data)
        return self.db

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self._snapshot)
        return False


if __name__ == "__main__":
    db = Database({"balance": 100})
    try:
        with Transaction(db):
            db.data["balance"] = 50
            raise RuntimeError("Network crash mid-transaction!")
    except RuntimeError as e:
        print(f"Exception propagated: {e} | Rolled back balance: {db.data['balance']}")


def test_transaction_commit():
    db = Database({"a": 1})
    with Transaction(db):
        db.data["a"] = 2
        db.data["b"] = 3
    assert db.data == {"a": 2, "b": 3}


def test_transaction_rollback_and_propagate():
    db = Database({"items": [1, 2]})
    with pytest.raises(ValueError):
        with Transaction(db):
            db.data["items"].append(3)
            db.data["new"] = True
            raise ValueError("Abort!")
    assert db.data == {"items": [1, 2]}


def test_transaction_empty_db():
    db = Database()
    with pytest.raises(KeyError):
        with Transaction(db):
            db.data["temp"] = 123
            _ = db.data["missing"]
    assert db.data == {}
