from abc import ABC, abstractmethod
import pytest

class Readable(ABC):
    """Interface for readable resources."""
    @abstractmethod
    def read(self) -> str: """Read content."""

class Writable(ABC):
    """Interface for writable resources."""
    @abstractmethod
    def write(self, text: str) -> None: """Write content."""

class MemoryFile(Readable, Writable):
    """Read-write in-memory file."""
    def __init__(self, content: str = ""): self._content = content
    def read(self) -> str: return self._content
    def write(self, text: str) -> None: self._content = text

class ReadOnlyFile(Readable):
    """Read-only file."""
    def __init__(self, content: str): self._content = content
    def read(self) -> str: return self._content

def copy(src: object, dst: object) -> None:
    """Copy content from Readable src to Writable dst."""
    if not isinstance(src, Readable):
        raise TypeError("Source must implement Readable")
    if not isinstance(dst, Writable):
        raise TypeError("Destination must implement Writable")
    dst.write(src.read())

if __name__ == "__main__":
    source = ReadOnlyFile("Important config data")
    target = MemoryFile()
    copy(source, target)
    print("Copied content:", target.read())

def test_copy_normal():
    src = ReadOnlyFile("Hello")
    dst = MemoryFile()
    copy(src, dst)
    assert dst.read() == "Hello"

def test_copy_type_errors():
    ro = ReadOnlyFile("Data")
    with pytest.raises(TypeError): copy(ro, ro)
    with pytest.raises(TypeError): copy("not readable", MemoryFile())

def test_interfaces_abstract():
    with pytest.raises(TypeError): Readable()  # type: ignore
    with pytest.raises(TypeError): Writable()  # type: ignore
