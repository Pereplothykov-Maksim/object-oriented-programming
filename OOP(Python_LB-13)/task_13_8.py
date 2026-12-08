from abc import ABC, abstractmethod
import pytest


class TextEditor:
    """Receiver holding mutable text buffer."""

    def __init__(self, text: str = "") -> None:
        self.text = text


class Command(ABC):
    """Command pattern interface supporting execution and undo."""

    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class InsertCommand(Command):
    """Inserts text at a specific index."""

    def __init__(self, editor: TextEditor, pos: int, text: str) -> None:
        self._ed = editor
        self._pos = pos
        self._text = text

    def execute(self) -> None:
        if not (0 <= self._pos <= len(self._ed.text)):
            raise IndexError("Position out of range")
        self._ed.text = self._ed.text[:self._pos] + self._text + self._ed.text[self._pos:]

    def undo(self) -> None:
        self._ed.text = self._ed.text[:self._pos] + self._ed.text[self._pos + len(self._text):]


class DeleteCommand(Command):
    """Deletes a slice of text starting at pos."""

    def __init__(self, editor: TextEditor, pos: int, length: int) -> None:
        self._ed = editor
        self._pos = pos
        self._len = length
        self._deleted = ""

    def execute(self) -> None:
        if self._len < 0 or not (0 <= self._pos <= len(self._ed.text)):
            raise IndexError("Invalid delete range")
        self._deleted = self._ed.text[self._pos:self._pos + self._len]
        self._ed.text = self._ed.text[:self._pos] + self._ed.text[self._pos + self._len:]

    def undo(self) -> None:
        self._ed.text = self._ed.text[:self._pos] + self._deleted + self._ed.text[self._pos:]


class History:
    """Command pattern invoker managing execute, undo, and redo stacks."""

    def __init__(self) -> None:
        self._done: list[Command] = []
        self._undone: list[Command] = []

    def execute(self, cmd: Command) -> None:
        cmd.execute()
        self._done.append(cmd)
        self._undone.clear()

    def undo(self) -> None:
        if self._done:
            cmd = self._done.pop()
            cmd.undo()
            self._undone.append(cmd)

    def redo(self) -> None:
        if self._undone:
            cmd = self._undone.pop()
            cmd.execute()
            self._done.append(cmd)


def test_execute_undo_redo() -> None:
    ed, hist = TextEditor(), History()
    hist.execute(InsertCommand(ed, 0, "Hello World"))
    hist.execute(DeleteCommand(ed, 5, 6))
    assert ed.text == "Hello"

    hist.undo()
    assert ed.text == "Hello World"
    hist.redo()
    assert ed.text == "Hello"


def test_extension_new_command() -> None:
    class ClearCommand(Command):
        def __init__(self, editor: TextEditor) -> None:
            self._ed = editor
            self._backup = ""

        def execute(self) -> None:
            self._backup, self._ed.text = self._ed.text, ""

        def undo(self) -> None:
            self._ed.text = self._backup

    ed, hist = TextEditor("Keep me"), History()
    hist.execute(ClearCommand(ed))
    assert ed.text == ""
    hist.undo()
    assert ed.text == "Keep me"


def test_empty_undo_and_out_of_bounds() -> None:
    ed, hist = TextEditor("abc"), History()
    hist.undo()  # safe no-op
    hist.redo()  # safe no-op
    with pytest.raises(IndexError):
        hist.execute(InsertCommand(ed, 10, "x"))


if __name__ == "__main__":
    editor, history = TextEditor(), History()
    history.execute(InsertCommand(editor, 0, "Python"))
    history.execute(InsertCommand(editor, 6, " 3.12"))
    history.undo()
    print("Current text:", editor.text)
