with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

f = open("sample.txt", "r")
print("Is file closed?", f.closed)
f.close()
print("Is file closed?", f.closed)
