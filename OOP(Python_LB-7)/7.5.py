from typing import Protocol, runtime_checkable
import pytest

@runtime_checkable
class Drawable(Protocol):
    """Structural protocol for drawable objects."""
    def draw(self) -> str: ...

class Circle:
    """Circle without explicit inheritance."""
    def __init__(self, r: int): self.r = r
    def draw(self) -> str: return f"Drawing Circle(r={self.r})"

class Label:
    """Text label without explicit inheritance."""
    def __init__(self, text: str): self.text = text
    def draw(self) -> str: return f"Drawing Label('{self.text}')"

def render_all(items: list[object]) -> list[str]:
    """Render only items implementing Drawable protocol."""
    return [item.draw() for item in items if isinstance(item, Drawable)]

if __name__ == "__main__":
    scene = [Circle(5), "ignored text", Label("Start"), 42]
    for line in render_all(scene):
        print(line)

def test_render_all_normal():
    res = render_all([Circle(2), Label("Hi")])
    assert res == ["Drawing Circle(r=2)", "Drawing Label('Hi')"]

def test_render_all_filters_non_drawable():
    assert render_all([123, None, object(), Circle(1)]) == ["Drawing Circle(r=1)"]

def test_protocol_instantiation_error():
    with pytest.raises(TypeError):
        Drawable()  # type: ignore
