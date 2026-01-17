import os
os.system("cls")

word = input("So'zni kiriting: ").lower()

with open("uy ishi.txt", "r", encoding="utf-8") as f:
    text = f.read().lower()

if text.find(word) != -1:
    print("Siz kiritgan so'z faylda bor.")
else:
    print("Siz kiritgan so'z faylda yo'q.")
