from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest

@dataclass
class Student:
    """Student entity."""
    id: int
    name: str

class Repository(ABC):
    """Generic repository interface."""
    @abstractmethod
    def add(self, entity: Student) -> None: """Add entity."""
    @abstractmethod
    def get(self, entity_id: int) -> Student: """Get entity by ID."""
    @abstractmethod
    def all(self) -> list[Student]: """Return all entities."""
    @abstractmethod
    def remove(self, entity_id: int) -> None: """Remove entity by ID."""

class InMemoryRepository(Repository):
    """In-memory student repository."""
    def __init__(self): self._store: dict[int, Student] = {}
    def add(self, entity: Student) -> None:
        if entity.id in self._store:
            raise ValueError(f"Duplicate ID: {entity.id}")
        self._store[entity.id] = entity
    def get(self, entity_id: int) -> Student: return self._store[entity_id]
    def all(self) -> list[Student]: return list(self._store.values())
    def remove(self, entity_id: int) -> None: del self._store[entity_id]

if __name__ == "__main__":
    repo: Repository = InMemoryRepository()
    repo.add(Student(1, "Oleh"))
    repo.add(Student(2, "Anna"))
    print("Students:", repo.all())
    repo.remove(1)
    print("After removal:", repo.all())

def test_repo_crud():
    repo = InMemoryRepository()
    s1 = Student(1, "Ivan")
    repo.add(s1)
    assert repo.get(1) == s1 and repo.all() == [s1]
    repo.remove(1)
    assert repo.all() == []

def test_repo_duplicate_and_missing():
    repo = InMemoryRepository()
    repo.add(Student(1, "A"))
    with pytest.raises(ValueError): repo.add(Student(1, "B"))
    with pytest.raises(KeyError): repo.get(99)

def test_repo_abstract():
    with pytest.raises(TypeError):
        Repository()  # type: ignore
