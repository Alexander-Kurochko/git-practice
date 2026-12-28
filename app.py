from database import get_user


def add(a, b):
    return a + b


def get_user_name(user_id):
    return get_user(user_id)
