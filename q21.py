with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

f = open("sample.txt", "r")
print("Mode:", f.mode)
print(f.read())
f.close()
