import os
os.system("cls")

with open("uy ishi.txt", "r", encoding="utf-8") as f:
    numbers = f.read().split()

numbers = [int(num) for num in numbers]

average = sum(numbers) / len(numbers)

average_rounded = round(average)

print(average_rounded)
