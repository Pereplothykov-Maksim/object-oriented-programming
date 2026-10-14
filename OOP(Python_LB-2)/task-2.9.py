class Pizza:
    """Represents a pizza."""

    def __init__(self, size=30, toppings=None):
        """Initializes pizza and its toppings."""
        self.size = size
        self.toppings = list(toppings) if toppings is not None else []

    def add(self, topping):
        """Adds topping and returns pizza."""
        self.toppings.append(topping)
        return self

    def price(self):
        """Calculates pizza price."""
        return self.size + 10 * len(self.toppings)


p1, p2, p3 = Pizza(), Pizza(40), Pizza(35, ["mushrooms"])
p1.add("cheese").add("olives")
print(p1.price())
print(p2.price())
print(p3.price())

assert p1.price() == 50
assert p2.price() == 40
assert p1.add("tomatoes") is p1
assert p2.toppings == []
