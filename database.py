users = {
    1: "Alex",
    2: "John"
}


def get_user(user_id):
    return users.get(user_id)
