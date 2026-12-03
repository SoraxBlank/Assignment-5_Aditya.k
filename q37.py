with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

ch = "P"
with open("sample.txt", "r") as f:
    for line in f:
        if line.startswith(ch):
            print(line.strip())
