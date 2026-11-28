from abc import ABC, abstractmethod
import pytest


class Document(ABC):
    """Abstract document renderer."""

    @abstractmethod
    def render(self, elements: list[tuple]) -> str:
        """Render document elements."""


class PlainText(Document):
    """Plain text renderer."""

    def render(self, elements: list[tuple]) -> str:
        out = []
        for kind, val in elements:
            if kind == "heading":
                out.append(val.upper())
            elif kind == "paragraph":
                out.append(val)
            elif kind == "list":
                out.extend(f"- {item}" for item in val)
            else:
                raise ValueError("Unknown type")
        return "\n".join(out)


class Markdown(Document):
    """Markdown renderer."""

    def render(self, elements: list[tuple]) -> str:
        out = []
        for kind, val in elements:
            if kind == "heading":
                out.append(f"# {val}")
            elif kind == "paragraph":
                out.append(val)
            elif kind == "list":
                out.extend(f"* {item}" for item in val)
            else:
                raise ValueError("Unknown type")
        return "\n\n".join(out)


class Html(Document):
    """HTML renderer."""

    def render(self, elements: list[tuple]) -> str:
        out = []
        for kind, val in elements:
            if kind == "heading":
                out.append(f"<h1>{val}</h1>")
            elif kind == "paragraph":
                out.append(f"<p>{val}</p>")
            elif kind == "list":
                items = "".join(f"<li>{item}</li>" for item in val)
                out.append(f"<ul>{items}</ul>")
            else:
                raise ValueError("Unknown type")
        return "\n".join(out)


if __name__ == "__main__":
    doc = [
        ("heading", "Project Report"),
        ("paragraph", "All tasks are completed."),
        ("list", ["Design", "Coding", "Testing"]),
    ]
    for renderer in [PlainText(), Markdown(), Html()]:
        print(renderer.render(doc))
        print("-" * 20)


def test_render_normal():
    doc = [
        ("heading", "Title"),
        ("paragraph", "Body text"),
        ("list", ["Item one"]),
    ]
    assert PlainText().render(doc) == "TITLE\nBody text\n- Item one"
    assert Markdown().render(doc) == "# Title\n\nBody text\n\n* Item one"
    assert Html().render(doc) == "<h1>Title</h1>\n<p>Body text</p>\n<ul><li>Item one</li></ul>"


def test_render_empty():
    assert Html().render([]) == ""


def test_render_invalid():
    with pytest.raises(ValueError):
        PlainText().render([("table", "Some data")])
