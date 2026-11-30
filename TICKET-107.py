users_list = [
    {"id": 1, "name": "Alice", "age": 25, "is_active": True},
    {"id": 2, "name": "Bob", "age": 17, "is_active": False},
    {"id": 3, "name": "Charlie", "age": 30, "is_active": True}
]

def get_active_adult_names(users:list[dict[str, str | int | bool]]):
    return [user["name"] for user in users if user["age"] >= 18 and user["is_active"]]
    # active_names = []
    # for user in users:
    #     if user["age"] >= 18 and user["is_active"] == True:
    #         active_names.append(user['name'])
    # return active_names


print(get_active_adult_names(users_list))