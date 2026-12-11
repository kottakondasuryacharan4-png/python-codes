fs = frozenset([1, 2, 3, 4])
print(fs)
try:
    fs.add(5)
except AttributeError as e:
    print(e)
