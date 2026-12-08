from dataclasses import dataclass
from datetime import date
import pytest


@dataclass
class Book:
    isbn: str
    title: str
    borrowed: bool = False


@dataclass
class Reader:
    reader_id: str
    name: str


@dataclass(frozen=True)
class Loan:
    book: Book
    reader: Reader
    loan_date: date


class Library:
    def __init__(self) -> None:
        self._books: dict[str, Book] = {}
        self._readers: dict[str, Reader] = {}
        self.loans: list[Loan] = []

    def add_book(self, book: Book) -> None:
        if not book.isbn.strip():
            raise ValueError("Empty ISBN")
        self._books[book.isbn] = book

    def register_reader(self, reader: Reader) -> None:
        if not reader.reader_id.strip():
            raise ValueError("Empty ID")
        self._readers[reader.reader_id] = reader

    def lend(self, isbn: str, reader_id: str) -> Loan:
        book = self._books.get(isbn)
        if not book:
            raise KeyError("Book not found")
        reader = self._readers.get(reader_id)
        if not reader:
            raise KeyError("Reader not registered")
        if book.borrowed:
            raise ValueError("Book already borrowed")

        book.borrowed = True
        loan = Loan(book, reader, date.today())
        self.loans.append(loan)
        return loan


def test_lend_success() -> None:
    lib = Library()
    lib.add_book(Book("1", "Clean Code"))
    lib.register_reader(Reader("R1", "Alice"))
    loan = lib.lend("1", "R1")
    assert loan.book.borrowed and len(lib.loans) == 1


def test_lend_errors() -> None:
    lib = Library()
    lib.add_book(Book("1", "DDD"))
    lib.register_reader(Reader("R1", "Bob"))
    lib.register_reader(Reader("R2", "Max"))
    with pytest.raises(KeyError):
        lib.lend("999", "R1")
    with pytest.raises(KeyError):
        lib.lend("1", "NO_USER")
    lib.lend("1", "R1")
    with pytest.raises(ValueError):
        lib.lend("1", "R2")


def test_invalid_registration() -> None:
    lib = Library()
    assert lib.loans == []
    with pytest.raises(ValueError):
        lib.add_book(Book("", "Title"))
    with pytest.raises(ValueError):
        lib.register_reader(Reader("", "Name"))


if __name__ == "__main__":
    lib = Library()
    lib.add_book(Book("101", "Design Patterns"))
    lib.register_reader(Reader("U1", "Olena"))
    print("Loan:", lib.lend("101", "U1"))
