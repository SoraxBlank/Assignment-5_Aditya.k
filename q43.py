with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

if os.path.exists("renamed.txt"):
    os.remove("renamed.txt")

os.rename("sample.txt", "renamed.txt")
print("sample.txt exists:", os.path.exists("sample.txt"))
print("renamed.txt exists:", os.path.exists("renamed.txt"))
