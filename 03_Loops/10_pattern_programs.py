n = 5
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
num = 5
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial:", fact)
rows = 5
for i in range(rows):
    for j in range(i + 1):
        print("*", end=" ")
    print()
