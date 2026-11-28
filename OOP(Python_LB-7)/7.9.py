from abc import ABC, abstractmethod
import pytest

class Plugin(ABC):
    """Abstract data processing plugin."""
    @property
    @abstractmethod
    def name(self) -> str: """Plugin name."""
    @abstractmethod
    def run(self, data: str) -> str: """Transform data."""

class StripPlugin(Plugin):
    """Trims whitespace."""
    @property
    def name(self) -> str: return "strip"
    def run(self, data: str) -> str: return data.strip()

class ExclaimPlugin(Plugin):
    """Adds exclamation mark."""
    @property
    def name(self) -> str: return "exclaim"
    def run(self, data: str) -> str: return f"{data}!"

class PluginManager:
    """Registers and executes Plugin subclasses."""
    def __init__(self): self._plugins: list[Plugin] = []
    def register(self, cls: type[Plugin]) -> None:
        if not (isinstance(cls, type) and issubclass(cls, Plugin)) or cls is Plugin:
            raise TypeError("Only concrete Plugin subclasses allowed")
        self._plugins.append(cls())
    def run_all(self, data: str) -> str:
        for p in self._plugins:
            data = p.run(data)
        return data

if __name__ == "__main__":
    pm = PluginManager()
    pm.register(StripPlugin)
    pm.register(ExclaimPlugin)
    print("Result:", pm.run_all("   Hello world   "))

def test_plugin_manager_normal():
    pm = PluginManager()
    pm.register(StripPlugin)
    pm.register(ExclaimPlugin)
    assert pm.run_all("  hi ") == "hi!"

def test_plugin_manager_empty():
    assert PluginManager().run_all("raw") == "raw"

def test_plugin_invalid_registration():
    pm = PluginManager()
    with pytest.raises(TypeError): pm.register(str)  # type: ignore
    with pytest.raises(TypeError): pm.register(Plugin)
    with pytest.raises(TypeError): Plugin()  # type: ignore
