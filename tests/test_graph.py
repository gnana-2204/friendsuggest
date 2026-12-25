"""Checks that the friendship network behaves correctly."""
import pytest

from backend.app.graph import Graph


def test_friendship_goes_both_ways():
    """Both users see each other."""
    g = Graph()
    assert g.add_friendship(1, 2) is True
    assert g.neighbors(1) == {2}
    assert g.neighbors(2) == {1}


def test_no_self_or_duplicate_friendship():
    """Bad friendships are refused and not counted."""
    g = Graph()
    g.add_friendship(1, 2)
    assert g.add_friendship(2, 1) is False
    assert g.add_friendship(3, 3) is False
    assert g.num_edges == 1
    assert g.num_users == 2


def test_lonely_and_unknown_users():
    """A user can have no friends. Unknown users raise an error."""
    g = Graph()
    g.add_user(5)
    assert g.has_user(5)
    assert g.neighbors(5) == set()
    assert list(g.users()) == [5]
    with pytest.raises(KeyError):
        g.neighbors(99)
