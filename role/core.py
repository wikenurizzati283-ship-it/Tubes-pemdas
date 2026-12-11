role = [
    {
        "id": 1,
        "nama": "Owner"
    },
    {
        "id": 2,
        "nama": "Kasir"
    }
]


def get_all_role():
    return role


def get_role_by_id(id_role):
    for data in role:
        if data["id"] == id_role:
            return data
    return None