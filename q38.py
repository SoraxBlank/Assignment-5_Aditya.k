with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    data = f.read()

with open("upper.txt", "w") as f:
    f.write(data.upper())

with open("upper.txt", "r") as f:
    print(f.read())
