with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os

if os.path.exists("final.txt"):
    os.remove("final.txt")

os.rename("sample.txt", "final.txt")
print("File renamed to final.txt")
with open("final.txt", "r") as f:
    print(f.read())
