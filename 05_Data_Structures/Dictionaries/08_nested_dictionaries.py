users = {
    "user1": {"name": "Alice", "age": 25},
    "user2": {"name": "Bob", "age": 30}
}
print(users["user1"]["name"])
for user, info in users.items():
    print(user)
    for key in info:
        print(key + ":", info[key])
