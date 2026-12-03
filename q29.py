with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

position = 11
with open("sample.txt", "r") as f:
    f.seek(position)
    print("Reading from position", position)
    print(f.read())
