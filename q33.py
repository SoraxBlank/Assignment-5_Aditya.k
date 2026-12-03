with open("sample.txt", "w") as f:
    f.write("Python 3.12 was released in 2023!\nRoll no: 101, Marks: 95%\nHello World, Welcome to Python.\n")

digits = 0
special = 0
with open("sample.txt", "r") as f:
    data = f.read()
for ch in data:
    if ch.isdigit():
        digits += 1
    elif not ch.isalpha() and not ch.isspace():
        special += 1
print("Digits:", digits)
print("Special characters:", special)
