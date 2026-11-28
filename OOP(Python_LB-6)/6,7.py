from abc import ABC, abstractmethod
import pytest

class Media(ABC):
    """Abstract media item."""
    def __init__(self, title: str, sec: int):
        if sec <= 0: raise ValueError("Invalid duration")
        self.title, self._sec = title, sec
    def duration(self) -> int: """Return duration.""" ; return self._sec
    @abstractmethod
    def play(self) -> str: """Play item."""

class Song(Media):
    """Song media."""
    def play(self) -> str: return f"Song: {self.title}"

class Podcast(Media):
    """Podcast media."""
    def play(self) -> str: return f"Podcast: {self.title}"

class Video(Media):
    """Video media."""
    def play(self) -> str: return f"Video: {self.title}"

class MediaQueue:
    """Playback queue."""
    def __init__(self): self.items: list[Media] = []
    def add(self, item: Media) -> None: """Add item.""" ; self.items.append(item)
    def total_duration(self) -> int: """Total seconds.""" ; return sum(m.duration() for m in self.items)
    def play_all(self) -> list[str]: """Play all items.""" ; return [m.play() for m in self.items]

if __name__ == "__main__":
    q = MediaQueue()
    for m in [Song("S", 10), Podcast("P", 20), Video("V", 30)]: q.add(m)
    print(q.total_duration(), q.play_all())

def test_queue_normal():
    q = MediaQueue()
    q.add(Song("A", 10)); q.add(Podcast("B", 20)); q.add(Video("C", 30))
    assert q.total_duration() == 60 and q.play_all() == ["Song: A", "Podcast: B", "Video: C"]

def test_queue_empty():
    q = MediaQueue()
    assert q.total_duration() == 0 and q.play_all() == []

def test_media_invalid():
    with pytest.raises(ValueError): Song("Bad", 0)
