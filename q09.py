with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

word = "Python"
with open("sample.txt", "r") as f:
    for line in f:
        if word in line:
            print(line.strip())
