"""The friendship network: users are points, friendships are lines."""


class Graph:
    """Undirected graph with integer user IDs."""

    def __init__(self):
        """Start with an empty network."""
        # A set per user makes "are these two friends?" fast to answer.
        self._friends = {}
        self.num_edges = 0

    def add_user(self, u):
        """Add a user. Adding the same user again changes nothing."""
        self._friends.setdefault(u, set())

    def add_friendship(self, u, v):
        """Connect u and v. Return False for a self-loop or duplicate."""
        # Nobody can be their own friend.
        if u == v:
            return False
        self.add_user(u)
        self.add_user(v)
        if v in self._friends[u]:
            return False
        # Friendship goes both ways, so store it on both sides.
        self._friends[u].add(v)
        self._friends[v].add(u)
        self.num_edges += 1
        return True

    def neighbors(self, u):
        """Return u's friends. Raise KeyError if u is unknown."""
        return self._friends[u]

    def has_user(self, u):
        """Say whether u is in the network."""
        return u in self._friends

    def users(self):
        """Return all user IDs."""
        return self._friends.keys()

    @property
    def num_users(self):
        """Count the users."""
        return len(self._friends)
