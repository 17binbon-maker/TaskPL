string = input("Enter a string: ")
count = 0

for char in string:
    if char.isalpha() and char.lower() not in "aeiou":
        count += 1

print("Consonants =", count)