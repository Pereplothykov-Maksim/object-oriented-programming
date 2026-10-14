
class Registry:
    """Stores created objects."""
    instances = []

    def __init__(self, name):
        """Creates and registers an object."""
        self.name = name
        Registry.instances.append(self)

    @classmethod
    def all(cls):
        """Returns all objects."""
        return list(cls.instances)

    @classmethod
    def find(cls, name):
        """Finds objects by name."""
        return [obj for obj in cls.instances if obj.name == name]

    @classmethod
    def clear(cls):
        """Clears the registry."""
        cls.instances.clear()


Registry.clear()
r1, r2, r3 = Registry("John"), Registry("Alice"), Registry("John")
print([r.name for r in Registry.all()])
print([r.name for r in Registry.find("John")])

assert len(Registry.all()) == 3
assert len(Registry.find("John")) == 2
Registry.clear()
assert Registry.all() == []
