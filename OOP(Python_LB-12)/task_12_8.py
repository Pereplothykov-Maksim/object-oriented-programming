class ChatRoom:
    """GRASP Indirection: mediator decoupling ChatUser instances from direct references."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._members: set["ChatUser"] = set()

    def join(self, user: "ChatUser") -> None:
        """Add user to the chat room."""
        self._members.add(user)
        user._room = self

    def leave(self, user: "ChatUser") -> None:
        """Remove user from the chat room."""
        self._members.discard(user)
        if user._room is self:
            user._room = None

    def broadcast(self, sender: "ChatUser", text: str) -> None:
        """Deliver message to all members except the sender."""
        for member in self._members:
            if member is not sender:
                member._receive(sender.name, text)


class ChatUser:
    """Chat participant interacting solely through a ChatRoom mediator."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.inbox: list[str] = []
        self._room: ChatRoom | None = None

    def say(self, text: str) -> None:
        """Send a message to the current room or raise RuntimeError if outside."""
        if self._room is None:
            raise RuntimeError(f"{self.name} is not in a chat room.")
        self._room.broadcast(self, text)

    def _receive(self, sender_name: str, text: str) -> None:
        """Append incoming message to inbox."""
        self.inbox.append(f"{sender_name}: {text}")


if __name__ == "__main__":
    room = ChatRoom("General")
    alice, bob, max_u = ChatUser("Alice"), ChatUser("Bob"), ChatUser("Max")
    room.join(alice)
    room.join(bob)
    alice.say("Hello!")
    assert alice.inbox == [] and bob.inbox == ["Alice: Hello!"]

    room.leave(bob)
    alice.say("Anyone here?")
    assert bob.inbox == ["Alice: Hello!"]

    try:
        max_u.say("Hi")
        assert False, "Expected RuntimeError"
    except RuntimeError:
        pass
    print("Bob inbox:", bob.inbox)
