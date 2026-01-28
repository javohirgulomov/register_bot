import json

def read_users():
    try:
        with open("data/users.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return {}


def save_user(user_id, user_data):

    users = read_users()

    users[str(user_id)] = user_data

    with open("data/users.json", "w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


def is_registered(user_id):
    users = read_users()
    return str(user_id) in users