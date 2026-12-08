from abc import ABC, abstractmethod
import pytest


class Printer(ABC):
    @abstractmethod
    def print_doc(self, doc: str) -> str: ...


class Scanner(ABC):
    @abstractmethod
    def scan_doc(self) -> str: ...


class FaxSender(ABC):
    @abstractmethod
    def fax_doc(self, doc: str, number: str) -> str: ...


class OldPrinter(Printer):
    def print_doc(self, doc: str) -> str:
        return f"Printing: {doc}"


class MultiFunction(Printer, Scanner, FaxSender):
    def print_doc(self, doc: str) -> str:
        return f"MFP Print: {doc}"

    def scan_doc(self) -> str:
        return "Scanned content"

    def fax_doc(self, doc: str, number: str) -> str:
        return f"Fax '{doc}' -> {number}"


def run_print_job(printer: Printer, doc: str) -> str:
    if not doc.strip():
        raise ValueError("Empty document")
    return printer.print_doc(doc)


def test_old_printer_isp() -> None:
    p = OldPrinter()
    assert run_print_job(p, "Report") == "Printing: Report"
    assert not isinstance(p, (Scanner, FaxSender))


def test_multifunction_all_interfaces() -> None:
    mfp = MultiFunction()
    assert run_print_job(mfp, "Invoice") == "MFP Print: Invoice"
    assert mfp.scan_doc() == "Scanned content"
    assert mfp.fax_doc("Note", "123") == "Fax 'Note' -> 123"


def test_empty_doc_error() -> None:
    with pytest.raises(ValueError):
        run_print_job(OldPrinter(), "   ")


if __name__ == "__main__":
    print(run_print_job(OldPrinter(), "Contract.pdf"))
    print(run_print_job(MultiFunction(), "Resume.pdf"))
