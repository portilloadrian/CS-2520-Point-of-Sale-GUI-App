# Handles administrator login and password verification

import json
from pathlib import Path


def authenticate(username, password):
    admin_path = Path(__file__).parent / "admins.json"

    with open(admin_path, encoding="utf-8") as file:
        admins = json.load(file)["administrators"]

    for admin in admins:
        if (
            admin["admin_name"] == username
            and admin["password"] == password
            and admin["active"]
        ):
            return True

    return False
