
class Ticket:
    """Represents a ticket."""
    count = 0

    def __init__(self):
        """Creates a ticket with unique ID."""
        Ticket.count += 1
        self.id = Ticket.count

    @classmethod
    def created(cls):
        """Returns number of tickets."""
        return cls.count

t1, t2, t3 = Ticket(), Ticket(), Ticket()
print(t1.id, t2.id, t3.id, Ticket.created())

assert t2.id == t1.id + 1
assert t3.id == t2.id + 1
assert Ticket.created() >= 3
