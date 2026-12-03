with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

import os
import time

path = "sample.txt"
print("File name:", os.path.basename(path))
print("Absolute path:", os.path.abspath(path))
print("Extension:", os.path.splitext(path)[1])
print("Size in bytes:", os.path.getsize(path))
print("Last modified:", time.ctime(os.path.getmtime(path)))
print("Is a file:", os.path.isfile(path))
