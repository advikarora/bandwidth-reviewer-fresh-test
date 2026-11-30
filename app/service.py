def calculate_total(price, quantity):
    if quantity < 0:
        raise ValueError("quantity must be non-negative")
    return price * quantity


def get_user(users, user_id):
    if user_id not in users:
        raise KeyError(f"Unknown user: {user_id}")
    return users[user_id]
