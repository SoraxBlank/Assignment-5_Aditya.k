with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    print("Position at start:", f.tell())
    f.read(6)
    print("Position after reading 6 characters:", f.tell())
    f.read()
    print("Position at end:", f.tell())
