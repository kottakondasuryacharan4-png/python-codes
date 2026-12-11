nums = [1, 2, 3, 4, 5]
d = {x: x**2 for x in nums}
print(d)
d2 = {x: x**2 for x in nums if x % 2 == 0}
print(d2)
