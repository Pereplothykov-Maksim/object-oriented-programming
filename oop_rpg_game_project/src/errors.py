"""Custom exception hierarchy for the RPG Arena game."""


class GameError(Exception):
    """Base exception for all game domain errors."""


class InvalidCharacterError(GameError):
    """Raised when character attributes, stats, or factory types are invalid."""


class PartyFullError(GameError):
    """Raised when arena capacity limit is exceeded."""


class CharacterDefeatedError(GameError):
    """Raised when a defeated character attempts to perform an action."""
