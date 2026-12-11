matrix = [[1, 2], [3, 4], [5, 6]]
print(matrix[0][1])
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()
