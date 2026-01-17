import os
os.system("cls")

with open("uy shi.txt", "r", encoding="utf-8") as f:
    text = f.read()

words = text.split(" ")
new_words = []

for word in words:
    if word:
        new_words.append(word[0].upper() + word[1:])
    else:
        new_words.append(word)

result = " ".join(new_words)

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(result)