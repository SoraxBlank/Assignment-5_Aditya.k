with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    data = f.read()
print("Total characters:", len(data))
