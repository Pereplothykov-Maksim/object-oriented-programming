from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class ReportData:
    title: str
    values: tuple[float, ...]

    def total(self) -> float:
        return round(sum(self.values), 2)

    def avg(self) -> float:
        return round(sum(self.values) / len(self.values), 2) if self.values else 0.0


class Formatter(ABC):
    @abstractmethod
    def format(self, data: ReportData) -> str: ...


class TextFormatter(Formatter):
    def format(self, data: ReportData) -> str:
        return f"{data.title}: sum={data.total()}, avg={data.avg()}"


class CsvFormatter(Formatter):
    def format(self, data: ReportData) -> str:
        return f"title,sum,avg\n{data.title},{data.total()},{data.avg()}"


class Saver(ABC):
    @abstractmethod
    def save(self, path: str, content: str) -> None: ...


class FileSaver(Saver):
    def save(self, path: str, content: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)


class MemorySaver(Saver):
    def __init__(self) -> None:
        self.files: dict[str, str] = {}

    def save(self, path: str, content: str) -> None:
        self.files[path] = content


def run_report(data: ReportData, fmt: Formatter, saver: Saver, path: str) -> str:
    text = fmt.format(data)
    saver.save(path, text)
    return text


def test_text_and_memory_saver() -> None:
    data = ReportData("Sales", (10.0, 20.0, 30.0))
    saver = MemorySaver()
    out = run_report(data, TextFormatter(), saver, "a.txt")
    assert out == "Sales: sum=60.0, avg=20.0"
    assert saver.files["a.txt"] == out


def test_csv_formatter() -> None:
    data = ReportData("Q1", (5.0, 15.0))
    saver = MemorySaver()
    out = run_report(data, CsvFormatter(), saver, "q1.csv")
    assert out == "title,sum,avg\nQ1,20.0,10.0"


def test_empty_values() -> None:
    empty = ReportData("Empty", ())
    assert empty.total() == 0.0 and empty.avg() == 0.0


if __name__ == "__main__":
    d = ReportData("Revenue", (100, 250, 400))
    s = MemorySaver()
    print(run_report(d, TextFormatter(), s, "r.txt"))
    print(run_report(d, CsvFormatter(), s, "r.csv"))
