d = {"a": 1, "b": 2, "c": 3}
print(d.keys())
print(d.values())
print(d.items())
print(d.pop("b"))
print(d)
print(d.popitem())
print(d)
d.clear()
print(d)
d = {"x": 10}
d.setdefault("y", 20)
print(d)
keys = ["name", "age"]
d2 = dict.fromkeys(keys, "unknown")
print(d2)
