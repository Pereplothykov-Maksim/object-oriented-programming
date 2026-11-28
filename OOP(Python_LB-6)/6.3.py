class Duck:
    """Duck class."""
    def quote(self) -> str: """Duck quote.""" ; return "Quack!"

class Robot:
    """Robot class."""
    def quote(self) -> str: """Robot quote.""" ; return "Beep."

class Person:
    """Person class."""
    def quote(self) -> str: """Person quote.""" ; return "Hi!"

def chorus(objs: list[object]) -> list[str]:
    """Collect quotes from objects with quote()."""
    return [fn() for o in objs if callable(fn := getattr(o, "quote", None))]

if __name__ == "__main__":
    print(chorus([Duck(), 42, Robot(), "str", Person()]))

def test_chorus_normal():
    assert chorus([Duck(), Robot(), Person()]) == ["Quack!", "Beep.", "Hi!"]

def test_chorus_edge():
    assert chorus([]) == [] and chorus([None, 123]) == []

def test_chorus_non_callable():
    class Fake: quote = "not callable"
    assert chorus([Fake(), Duck()]) == ["Quack!"]
