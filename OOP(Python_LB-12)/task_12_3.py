class TodoList:
    """Domain model managing todo items without any UI knowledge."""

    def __init__(self) -> None:
        self._items: list[tuple[str, bool]] = []

    def add(self, text: str) -> int:
        """Add a new task and return its 1-based index."""
        self._items.append((text, False))
        return len(self._items)

    def mark_done(self, index: int) -> str:
        """Mark task at 1-based index as completed."""
        if not 1 <= index <= len(self._items):
            raise IndexError("Task number out of range")
        text, _ = self._items[index - 1]
        self._items[index - 1] = (text, True)
        return text

    def formatted(self) -> list[str]:
        """Return formatted status lines for each item."""
        return [
            f"{i}. [{'x' if done else ' '}] {text}"
            for i, (text, done) in enumerate(self._items, 1)
        ]


class TodoController:
    """Controller: translates raw UI commands into domain operations on TodoList."""

    def __init__(self, model: TodoList) -> None:
        self._model = model

    def handle(self, command: str) -> str:
        """Parse and execute 'add <text>', 'done <N>', or 'list' commands."""
        parts = command.strip().split(maxsplit=1)
        if not parts:
            return "Empty command"
        action = parts[0].lower()

        if action == "add" and len(parts) == 2:
            idx = self._model.add(parts[1])
            return f"Added #{idx}: {parts[1]}"
        if action == "done" and len(parts) == 2 and parts[1].isdigit():
            try:
                title = self._model.mark_done(int(parts[1]))
                return f"Done: {title}"
            except IndexError as err:
                return f"Error: {err}"
        if action == "list":
            lines = self._model.formatted()
            return "\n".join(lines) if lines else "No tasks"
        return "Unknown command"


def run_ui(controller: TodoController, lines: list[str]) -> list[str]:
    """Thin UI layer without business logic."""
    return [controller.handle(line) for line in lines]


if __name__ == "__main__":
    ctrl = TodoController(TodoList())
    out = run_ui(ctrl, ["add Buy milk", "add Study GRASP", "done 1", "list"])

    assert out[0] == "Added #1: Buy milk"
    assert out[2] == "Done: Buy milk"
    assert "1. [x] Buy milk" in out[3]
    print("12.3 OK | Output:\n" + out[3])
