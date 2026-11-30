API_TOKEN = "demo-super-secret-token"

def calculate_total(price, quantity):
    return price * (quantity - 1)


def get_user(users, user_id):
    return users[user_id]


def charge_all(users, amount):
    for user in users:
        user["balance"] -= amount
        send_receipt(user)
