from profile_validator import is_notified
import pytest


@pytest.mark.parametrize("user, expected", [
    ({"id": 1, "username": "agent@1", "settings": {"notifications": True}}, True),
    ({"id": 2, "username": "supervisor@1"}, False),
    ({"id": 3, "username": "admin@1", "settings": {}}, False),
    ({"id": 4, "username": "user@1", "settings": {"notifications": False}}, False),
])
def test_is_notified(user, expected):
    assert is_notified(user) == expected