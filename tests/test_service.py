from app.service import calculate_total, get_user


def test_calculate_total():
    assert calculate_total(4, 3) == 12


def test_get_user():
    users = {"a": {"name": "Alice"}}
    assert get_user(users, "a")["name"] == "Alice"
