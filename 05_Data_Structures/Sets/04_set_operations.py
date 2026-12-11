a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a.union(b))
print(a | b)
print(a.intersection(b))
print(a & b)
print(a.difference(b))
print(a - b)
print(a.symmetric_difference(b))
print(a ^ b)
print({1, 2}.issubset(a))
print(a.issuperset({1, 2}))
print({1, 2}.isdisjoint({5, 6}))
a.intersection_update(b)
print(a)
x = {1, 2, 3}
y = {3, 4}
x.difference_update(y)
print(x)
z = {1, 2}
w = {2, 3}
z.symmetric_difference_update(w)
print(z)
