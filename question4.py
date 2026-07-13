s = input("Enter a string: ")

word = ""
words = []

for ch in s:
    if ch != " ":
        word = word + ch
    else:
        words.append(word)
        word = ""

words.append(word)

for i in range(len(words) - 1, -1, -1):
    print(words[i], end=" ")