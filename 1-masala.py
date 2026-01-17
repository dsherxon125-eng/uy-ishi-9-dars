import os
os.system("cls")

with open("uy ishi.txt", "r") as f:
    numbers = f.read().split()

text = "".join(chr(int(num)) for num in numbers)

with open("output.txt", "w") as f:
    f.write(text)
