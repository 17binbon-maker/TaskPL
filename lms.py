import random
n, m = map(int, input().split())
matrix = [[random.randint(1, 10) for j in range(m)] for i in range(n)]
print("Matrix:")
for row in matrix:
    print(*row)
for i in range(n):
    print(f"Row {i}: {sum(matrix[i])}")