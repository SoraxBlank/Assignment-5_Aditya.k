with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

f = open("sample.txt", "a")
print("Mode:", f.mode)
f.write("This line is added using append mode.\n")
f.close()

with open("sample.txt", "r") as f:
    print(f.read())
