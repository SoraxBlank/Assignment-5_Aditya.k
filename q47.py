with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

paths = ["sample.txt", ".", "missing.txt"]
for p in paths:
    if os.path.isfile(p):
        print(p, "is a file")
    elif os.path.isdir(p):
        print(p, "is a directory")
    else:
        print(p, "does not exist")
