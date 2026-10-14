
class Config:
    """Stores application settings."""
    defaults = {"language": "en", "theme": "light", "volume": 50}

    def __init__(self, settings=None):
        """Initializes individual settings."""
        self.settings = dict(settings) if settings else {}

    def get(self, key):
        """Returns custom or default setting."""
        return self.settings.get(key, self.defaults.get(key))

c1, c2, c3 = Config({"theme": "dark"}), Config({"volume": 80}), Config()
print(c3.get("language"))
print(c2.get("volume"))
print(c1.get("theme"))

c1.settings["theme"] = "blue"
assert c1.get("theme") == "blue"
assert c2.get("theme") == "light"
assert c3.get("language") == "en"
