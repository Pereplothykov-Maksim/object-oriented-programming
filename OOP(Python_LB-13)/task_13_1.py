from abc import ABC, abstractmethod
from typing import Any
import pytest


class ConfigStore(ABC):
    """Abstract configuration store."""

    @abstractmethod
    def set(self, key: str, value: Any) -> None: ...

    @abstractmethod
    def get(self, key: str, default: Any = None) -> Any: ...


class AppConfig(ConfigStore):
    """Singleton pattern: single shared configuration instance."""

    _instance: "AppConfig | None" = None

    def __new__(cls) -> "AppConfig":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._data = {}
        return cls._instance

    def set(self, key: str, value: Any) -> None:
        if not key or not key.strip():
            raise ValueError("Empty key")
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    @classmethod
    def reset(cls) -> None:
        cls._instance = None


def read_cfg(store: ConfigStore, key: str) -> Any:
    return store.get(key)


def test_singleton_shared() -> None:
    AppConfig.reset()
    a, b = AppConfig(), AppConfig()
    assert a is b
    a.set("env", "prod")
    assert read_cfg(b, "env") == "prod"


def test_reset_and_default() -> None:
    AppConfig.reset()
    assert AppConfig().get("missing", 0) == 0
    AppConfig().set("x", 1)
    AppConfig.reset()
    assert AppConfig().get("x") is None


def test_invalid_key() -> None:
    AppConfig.reset()
    with pytest.raises(ValueError):
        AppConfig().set(" ", 1)


if __name__ == "__main__":
    AppConfig.reset()
    c1, c2 = AppConfig(), AppConfig()
    c1.set("mode", "fast")
    print("Same:", c1 is c2, "| mode:", read_cfg(c2, "mode"))
