string = input("Enter a string: ")

for char in string:
    if string.count(char) == 1:
        print(char)
        break
else:
    print("No non-repeating character")