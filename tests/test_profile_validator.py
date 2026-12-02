from profile_validator import is_notified
import pytest

def test_agent_with_notifications_on():
    agent = {"id": 1, "username": "agent@1", "settings": {"notifications": True}}
    assert is_notified(agent) == True


def test_supervisor_with_no_settings():
    supervisor = {"id": 2, "username": "supervisor@1"}
    assert is_notified(supervisor) == False


def test_admin_with_empty_settings():
    admin = {"id": 3, "username": "admin@1", "settings": {}}
    assert is_notified(admin) == False


def test_user_with_notifications_off():
    user = {"id": 4, "username": "user@1", "settings": {"notifications": False}}
    assert is_notified(user) == False


@pytest.mark.parametrize("user, expected", [
    ({"id": 1, "username": "agent@1", "settings": {"notifications": True}}, True),
    ({"id": 2, "username": "supervisor@1"}, False),
    ({"id": 3, "username": "admin@1", "settings": {}}, False),
    ({"id": 4, "username": "user@1", "settings": {"notifications": False}}, False),
])
def test_is_notified(user, expected):
    assert is_notified(user) == expected