import copy
import pytest


class Song:
    """Mutable song entity."""

    def __init__(self, title: str, artist: str):
        if not title:
            raise ValueError("Title cannot be empty")
        self.title = title
        self.artist = artist


class Playlist:
    """Playlist aggregating Song objects with shallow and deep copy support."""

    def __init__(self, name: str, songs: list[Song] | None = None):
        self.name = name
        self._songs: list[Song] = list(songs) if songs else []

    def add(self, song: Song) -> None:
        self._songs.append(song)

    @property
    def songs(self) -> tuple[Song, ...]:
        return tuple(self._songs)

    def shallow_copy(self) -> "Playlist":
        return copy.copy(self)

    def deep_copy(self) -> "Playlist":
        return copy.deepcopy(self)

    def __copy__(self) -> "Playlist":
        return Playlist(self.name, self._songs)

    def __deepcopy__(self, memo) -> "Playlist":
        return Playlist(self.name, copy.deepcopy(self._songs, memo))


if __name__ == "__main__":
    original = Playlist("Favorites", [Song("Yesterday", "Beatles")])
    shallow = original.shallow_copy()
    deep = original.deep_copy()

    shallow.songs[0].title = "Changed in Shallow"
    print("Original after shallow edit:", original.songs[0].title)
    print("Deep copy remains untouched:", deep.songs[0].title)


def test_shallow_copy_shares_songs():
    orig = Playlist("Mix", [Song("Track 1", "Artist")])
    sh = orig.shallow_copy()
    sh.songs[0].title = "Updated"
    assert orig.songs[0].title == "Updated"


def test_deep_copy_isolates_songs():
    orig = Playlist("Mix", [Song("Track 1", "Artist")])
    dp = orig.deep_copy()
    dp.songs[0].title = "Isolated"
    assert orig.songs[0].title == "Track 1"


def test_playlist_empty_and_invalid():
    empty = Playlist("Empty")
    assert empty.deep_copy().songs == ()
    with pytest.raises(ValueError):
        Song("", "Artist")
