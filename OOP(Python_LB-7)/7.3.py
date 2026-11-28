from abc import ABC, abstractmethod
import pytest

class Storage(ABC):
    """Abstract key-value storage."""
    @abstractmethod
    def save(self, key: str, value: object) -> None: """Save value."""
    @abstractmethod
    def load(self, key: str) -> object: """Load value."""
    @abstractmethod
    def delete(self, key: str) -> None: """Delete key."""
    @abstractmethod
    def keys(self) -> list[str]: """List all keys."""

class MemoryStorage(Storage):
    """In-memory dictionary storage."""
    def __init__(self): self._data: dict[str, object] = {}
    def save(self, key: str, value: object) -> None: self._data[key] = value
    def load(self, key: str) -> object: return self._data[key]
    def delete(self, key: str) -> None: del self._data[key]
    def keys(self) -> list[str]: return list(self._data.keys())

class CountingStorage(Storage):
    """Wrapper counting storage operations."""
    def __init__(self, inner: Storage):
        self.inner = inner
        self.ops = 0
    def save(self, key: str, value: object) -> None: self.ops += 1; self.inner.save(key, value)
    def load(self, key: str) -> object: self.ops += 1; return self.inner.load(key)
    def delete(self, key: str) -> None: self.ops += 1; self.inner.delete(key)
    def keys(self) -> list[str]: self.ops += 1; return self.inner.keys()

def backup(src: Storage, dst: Storage) -> None:
    """Copy all keys from src storage to dst storage."""
    for k in src.keys():
        dst.save(k, src.load(k))

if __name__ == "__main__":
    primary = CountingStorage(MemoryStorage())
    primary.save("user", "Alice")
    primary.save("role", "Admin")
    mirror = MemoryStorage()
    backup(primary, mirror)
    print(f"Backed up keys: {mirror.keys()}, Total operations: {primary.ops}")

def test_storage_and_backup():
    src = CountingStorage(MemoryStorage())
    dst = MemoryStorage()
    src.save("a", 1)
    backup(src, dst)
    assert dst.load("a") == 1 and src.ops == 4

def test_storage_missing_key():
    st = MemoryStorage()
    with pytest.raises(KeyError): st.load("missing")
    with pytest.raises(KeyError): st.delete("missing")

def test_storage_abstract():
    with pytest.raises(TypeError):
        Storage()  # type: ignore
