from typing import Iterator, overload
import unittest


class Playlist:
    """Ordered collection of song titles supporting container protocols."""

    def __init__(self, songs: list[str] | None = None) -> None:
        """Initialize playlist with validated non-empty song titles."""
        self._songs: list[str] = []
        if songs is not None:
            if not isinstance(songs, list) or any(not isinstance(s, str) or not s.strip() for s in songs):
                raise ValueError("Songs must be a list of non-empty strings.")
            self._songs = [s.strip() for s in songs]

    def __str__(self) -> str:
        """Return comma-separated song list."""
        return f"Playlist({', '.join(self._songs)})"

    def __repr__(self) -> str:
        """Return unambiguous representation."""
        return f"Playlist({self._songs!r})"

    def __len__(self) -> int:
        """Return number of songs."""
        return len(self._songs)

    @overload
    def __getitem__(self, index: int) -> str: ...
    @overload
    def __getitem__(self, index: slice) -> "Playlist": ...

    def __getitem__(self, index: int | slice) -> "str | Playlist":
        """Support single indexing and slicing."""
        if isinstance(index, slice):
            return Playlist(self._songs[index])
        return self._songs[index]

    def __contains__(self, song: object) -> bool:
        """Support 'in' membership test."""
        return song in self._songs

    def __iter__(self) -> Iterator[str]:
        """Iterate over song titles."""
        return iter(self._songs)

    def __bool__(self) -> bool:
        """Return True if playlist is non-empty."""
        return bool(self._songs)
    
    def __eq__(self, other: object) -> bool:
        """Check equality of two playlists by their song lists."""
        if not isinstance(other, Playlist):
            return NotImplemented
        return self._songs == other._songs

    def __add__(self, other: object) -> "Playlist":
        """Concatenate two playlists into a new Playlist."""
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(self._songs + other._songs)

    def __iadd__(self, song: object) -> "Playlist":
        """Append a single song title in-place via +=."""
        if not isinstance(song, str) or not song.strip():
            raise ValueError("Can only append a non-empty song title string.")
        self._songs.append(song.strip())
        return self


class TestPlaylist(unittest.TestCase):
    """Unit tests for Playlist."""

    def test_container_and_ops(self) -> None:
        """Test len, indexing, slicing, in, iter, +, and +=."""
        p1 = Playlist(["Song A", "Song B"])
        p1 += "Song C"
        self.assertEqual(len(p1), 3)
        self.assertIn("Song B", p1)
        self.assertEqual(p1[1:], Playlist(["Song B", "Song C"]))
        p2 = p1 + Playlist(["Song D"])
        self.assertEqual(list(p2), ["Song A", "Song B", "Song C", "Song D"])

    def test_empty_boundary(self) -> None:
        """Test empty playlist truthiness and length."""
        empty = Playlist()
        self.assertFalse(empty)
        self.assertEqual(len(empty), 0)

    def test_invalid_inputs(self) -> None:
        """Test ValueError on blank song titles."""
        with self.assertRaises(ValueError):
            Playlist([""])
        with self.assertRaises(ValueError):
            p = Playlist()
            p += "   "


if __name__ == "__main__":
    pl = Playlist(["Track 1", "Track 2"])
    pl += "Track 3"
    print(f"{pl}, count: {len(pl)}")
    unittest.main()
