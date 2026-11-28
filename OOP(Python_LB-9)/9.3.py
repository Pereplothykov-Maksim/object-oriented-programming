import pytest


class AppConfigError(Exception):
    """Base configuration exception."""


class ConfigError(AppConfigError):
    """Raised when configuration parameter is missing or invalid."""

    def __init__(self, key: str, reason: str):
        self.key = key
        self.reason = reason
        super().__init__(f"Config error for '{key}': {reason}")


def load_port(config: dict) -> int:
    """Extract and validate TCP port (1..65535) from config."""
    try:
        raw = config["port"]
    except KeyError as exc:
        raise ConfigError("port", "Missing required key") from exc

    try:
        if isinstance(raw, bool):
            raise ValueError("Boolean is not a valid port")
        port = int(raw)
    except (ValueError, TypeError) as exc:
        raise ConfigError("port", f"Cannot convert {raw!r} to int") from exc

    if not (1 <= port <= 65535):
        raise ConfigError("port", f"Port {port} out of range 1..65535")
    return port


if __name__ == "__main__":
    for cfg in [{"port": "8080"}, {}, {"port": "abc"}, {"port": 70000}]:
        try:
            print("Loaded port:", load_port(cfg))
        except ConfigError as e:
            print(f"{e} | __cause__={type(e.__cause__).__name__ if e.__cause__ else None}")


def test_load_port_valid_boundaries():
    assert load_port({"port": 1}) == 1
    assert load_port({"port": "65535"}) == 65535


def test_load_port_chained_exceptions():
    with pytest.raises(ConfigError) as exc_missing:
        load_port({})
    assert isinstance(exc_missing.value.__cause__, KeyError)

    with pytest.raises(ConfigError) as exc_bad_val:
        load_port({"port": "not_int"})
    assert isinstance(exc_bad_val.value.__cause__, ValueError)


def test_load_port_out_of_range():
    with pytest.raises(ConfigError) as exc_low:
        load_port({"port": 0})
    assert exc_low.value.key == "port" and exc_low.value.__cause__ is None
    with pytest.raises(ConfigError):
        load_port({"port": 65536})
