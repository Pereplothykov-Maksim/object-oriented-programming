from typing import Optional
import pytest


class File:
    """Leaf file node with name and size."""

    def __init__(self, name: str, size: int):
        if not name or size < 0:
            raise ValueError("Invalid file name or size")
        self.name = name
        self.size = size

    def total_size(self) -> int:
        return self.size

    def count_files(self) -> int:
        return 1

    def find(self, name: str, prefix: str = "") -> Optional[str]:
        path = f"{prefix}/{self.name}" if prefix else self.name
        return path if self.name == name else None


class Folder:
    """Composite folder containing files and subfolders (recursive composition)."""

    def __init__(self, name: str):
        if not name:
            raise ValueError("Folder name required")
        self.name = name
        self._children: list[File | Folder] = []

    def add(self, item: "File | Folder") -> None:
        self._children.append(item)

    def total_size(self) -> int:
        return sum(child.total_size() for child in self._children)

    def count_files(self) -> int:
        return sum(child.count_files() for child in self._children)

    def find(self, name: str, prefix: str = "") -> Optional[str]:
        current = f"{prefix}/{self.name}" if prefix else self.name
        if self.name == name:
            return current
        for child in self._children:
            found = child.find(name, current)
            if found is not None:
                return found
        return None


if __name__ == "__main__":
    root = Folder("root")
    docs = Folder("docs")
    docs.add(File("report.pdf", 120))
    docs.add(File("notes.txt", 30))
    root.add(docs)
    root.add(File("main.py", 50))

    print(f"Total size: {root.total_size()} KB | Files: {root.count_files()}")
    print("Path to notes.txt:", root.find("notes.txt"))


def test_folder_tree_normal():
    root = Folder("root")
    sub = Folder("dir")
    sub.add(File("file", 100))
    root.add(sub)
    root.add(File("readme", 20))
    assert root.total_size() == 120
    assert root.count_files() == 2
    assert root.find("file") == "root/dir/file"


def test_folder_empty_and_missing():
    empty = Folder("empty")
    assert empty.total_size() == 0
    assert empty.count_files() == 0
    assert empty.find("ghost") is None


def test_file_invalid():
    with pytest.raises(ValueError):
        File("bad", -5)
