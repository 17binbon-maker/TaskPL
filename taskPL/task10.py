a = list(map(int, input().split()))
x = int(input())

i = 0
while i < len(a) and a[i] >= x:
    i += 1

print(i + 1)