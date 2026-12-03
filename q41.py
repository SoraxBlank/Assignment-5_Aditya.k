with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

for name in ["sample.txt", "missing.txt"]:
    if os.path.exists(name):
        print(name, "exists")
    else:
        print(name, "does not exist")
