with open("notes.txt", "w") as f:
    f.write("This is the first line.\n")

with open("notes.txt", "a") as f:
    f.write("This line was appended.\n")

with open("notes.txt", "r") as f:
    print(f.read())
