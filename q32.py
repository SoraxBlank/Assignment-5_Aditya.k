with open("sample.txt", "w") as f:
    f.write("Python is Easy To Learn\nFiles Are Useful\nPractice Makes Perfect\n")

upper = 0
lower = 0
with open("sample.txt", "r") as f:
    data = f.read()
for ch in data:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
