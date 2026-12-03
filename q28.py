with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    print("Position:", f.tell())
    f.seek(7)
    print("Position after seek(7):", f.tell())
    print(f.read(10))
    f.seek(0)
    print("Position after seek(0):", f.tell())
    print(f.read(6))
