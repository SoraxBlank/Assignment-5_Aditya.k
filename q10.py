with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line.strip())
