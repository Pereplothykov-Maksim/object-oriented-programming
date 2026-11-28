from abc import ABC, abstractmethod
import pytest

class TextFormatter(ABC):
    """Base formatter."""
    @abstractmethod
    def format(self, s: str) -> str: """Format string."""

class UpperFormatter(TextFormatter):
    """Uppercase formatter."""
    def format(self, s: str) -> str: return s.upper()

class ReverseFormatter(TextFormatter):
    """Reverse formatter."""
    def format(self, s: str) -> str: return s[::-1]

class TrimFormatter(TextFormatter):
    """Trim whitespace formatter."""
    def format(self, s: str) -> str: return s.strip()

class CensorFormatter(TextFormatter):
    """Censor banned words."""
    def __init__(self, words: list[str]): self.words = words
    def format(self, s: str) -> str:
        for w in self.words:
            if w: s = s.replace(w, "*" * len(w))
        return s

class Pipeline:
    """Sequential text formatting pipeline."""
    def __init__(self, formatters: list[TextFormatter]): self.formatters = formatters
    def run(self, text: str) -> str:
        """Apply all formatters."""
        if not isinstance(text, str): raise TypeError("Expected str")
        for f in self.formatters: text = f.format(text)
        return text

if __name__ == "__main__":
    print(Pipeline([TrimFormatter(), CensorFormatter(["bad"]), UpperFormatter()]).run("  bad code  "))

def test_pipeline_normal():
    assert Pipeline([TrimFormatter(), CensorFormatter(["no"]), UpperFormatter()]).run(" no way ") == "** WAY"

def test_pipeline_edge():
    assert Pipeline([ReverseFormatter()]).run("abc") == "cba" and Pipeline([]).run("") == ""

def test_pipeline_invalid():
    with pytest.raises(TypeError): Pipeline([]).run(123)  # type: ignore
