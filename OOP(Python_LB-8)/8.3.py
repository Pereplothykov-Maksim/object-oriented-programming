import pytest


class Book:
    """Independent book entity (aggregation)."""

    def __init__(self, title: str, author: str):
        if not title:
            raise ValueError("Title required")
        self.title = title
        self.author = author


class Library:
    """Library aggregating independent Book objects."""

    def __init__(self, books: list[Book] | None = None):
        self._books: list[Book] = list(books) if books else []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def take_book(self, title: str) -> Book:
        for i, book in enumerate(self._books):
            if book.title == title:
                return self._books.pop(i)
        raise LookupError(f"Book '{title}' not available")

    @property
    def titles(self) -> tuple[str, ...]:
        return tuple(b.title for b in self._books)


class Reader:
    """Reader borrowing books from a Library (aggregation)."""

    def __init__(self, name: str):
        self.name = name
        self._borrowed: list[Book] = []

    def borrow(self, library: Library, title: str) -> Book:
        book = library.take_book(title)
        self._borrowed.append(book)
        return book

    def give_back(self, library: Library, title: str) -> None:
        for i, book in enumerate(self._borrowed):
            if book.title == title:
                library.add_book(self._borrowed.pop(i))
                return
        raise LookupError(f"Reader does not have '{title}'")

    @property
    def borrowed_titles(self) -> tuple[str, ...]:
        return tuple(b.title for b in self._borrowed)


if __name__ == "__main__":
    b1 = Book("1984", "George Orwell")
    b2 = Book("Dune", "Frank Herbert")
    lib = Library([b1, b2])
    reader = Reader("Max")

    reader.borrow(lib, "1984")
    print("Library:", lib.titles, "| Reader:", reader.borrowed_titles)
    del lib
    print("Book still exists after library deletion:", b2.title)


def test_borrow_and_return():
    b = Book("Clean Code", "R. Martin")
    lib = Library([b])
    r = Reader("Anna")
    r.borrow(lib, "Clean Code")
    assert lib.titles == () and r.borrowed_titles == ("Clean Code",)
    r.give_back(lib, "Clean Code")
    assert lib.titles == ("Clean Code",) and r.borrowed_titles == ()


def test_books_survive_library_deletion():
    b = Book("Python", "Guido")
    lib = Library([b])
    del lib
    assert b.title == "Python"


def test_missing_book_errors():
    lib = Library()
    r = Reader("Bob")
    with pytest.raises(LookupError):
        r.borrow(lib, "Unknown")
    with pytest.raises(LookupError):
        r.give_back(lib, "Unknown")
