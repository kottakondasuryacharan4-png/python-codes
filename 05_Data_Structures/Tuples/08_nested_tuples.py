t = ((1, 2), (3, 4), (5, 6))
print(t[0][1])
for row in t:
    for item in row:
        print(item, end=" ")
    print()
