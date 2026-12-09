string = input("Enter a string: ")
words = string.split()

longest = max(words, key=len)

print(longest)