with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

print("Before delete:", os.path.exists("sample.txt"))
os.remove("sample.txt")
print("After delete:", os.path.exists("sample.txt"))
