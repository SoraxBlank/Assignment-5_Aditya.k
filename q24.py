with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

f = open("sample.txt", "r+")
print("Mode:", f.mode)
print("Reading:")
print(f.read())
f.write("Added using r+ mode.\n")
f.seek(0)
print("After writing:")
print(f.read())
f.close()
