with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as source:
    data = source.read()

with open("copy.txt", "w") as target:
    target.write(data)

with open("copy.txt", "r") as f:
    print("Copied content:")
    print(f.read())
