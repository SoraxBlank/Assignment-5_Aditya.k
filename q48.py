with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

path = "sample.txt"
if os.path.exists(path):
    print(path, "exists")
    print("Size:", os.path.getsize(path), "bytes")
else:
    print(path, "does not exist")
print("missing.txt exists:", os.path.exists("missing.txt"))
