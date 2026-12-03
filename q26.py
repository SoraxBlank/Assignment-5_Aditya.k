with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

f = open("sample.txt", "a+")
print("Mode:", f.mode)
f.write("Added using a+ mode.\n")
f.seek(0)
print(f.read())
f.close()
