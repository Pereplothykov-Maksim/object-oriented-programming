from collections.abc import Sequence
import pytest

class Countdown(Sequence):
    """Countdown sequence from n down to 1."""
    def __init__(self, n: int):
        if n < 0: raise ValueError("n cannot be negative")
        self.n = n
    def __len__(self) -> int: return self.n
    def __getitem__(self, index: int) -> int:
        if index < 0: index += self.n
        if not (0 <= index < self.n): raise IndexError("Index out of range")
        return self.n - index

if __name__ == "__main__":
    cd = Countdown(5)
    print("Elements:", list(cd))
    print("Contains 3:", 3 in cd, "| Index of 2:", cd.index(2), "| Count of 4:", cd.count(4))

def test_countdown_sequence_features():
    cd = Countdown(4)
    assert list(cd) == [4, 3, 2, 1]
    assert 3 in cd and 5 not in cd
    assert cd.index(2) == 2 and cd.count(4) == 1
    assert cd[-1] == 1

def test_countdown_empty():
    cd = Countdown(0)
    assert len(cd) == 0 and list(cd) == []
    with pytest.raises(IndexError): _ = cd[0]

def test_countdown_invalid_and_abc():
    with pytest.raises(ValueError): Countdown(-1)
    with pytest.raises(TypeError): Sequence()  # type: ignore
