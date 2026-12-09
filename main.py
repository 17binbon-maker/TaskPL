import random
'''
n = int(input())
numbers = []
for i in range(n):
    value = random.randint(0, 100)
    numbers.append(value)
print(numbers)
'''
#s = input()
#print(s.split())
'''

numbers = list(map(int, input().split()))
print(numbers)
print(*numbers)
for item in numbers:
    print(item)
for i in range(len(numbers)):
    print(numbers[i])
'''
'''
import random
n = int(input())
m = int(input())
matrix = []
for i in range(n):
    row = []
    for j in range(m):
        row.append(random.randint(1, 200))
    matrix.append(row)
for i in range(n):
    for j in range(m):
        print(matrix[i][j], end=' '
'''

name = "Aibek"
age = 19
gpa = 3.55
#text = "My name is " + name + ". I am " + str(age) + " years old, My gpa is " + str(gpa) + "."
text = "My name is {name}, I am {age} years old, My gpa is {gpa}"
print(text)