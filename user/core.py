from database import users, role, cari_data

def login_user(username, password):
    for user in users:
        if user["username"] == username and user["password"] == password:
            return user, cari_data(role, user["id_role"])
    return None, None