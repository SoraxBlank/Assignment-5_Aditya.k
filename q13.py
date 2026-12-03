lines = ["Python is simple\n", "Python is powerful\n", "Python is popular\n"]
with open("lines.txt", "w") as f:
    f.writelines(lines)

with open("lines.txt", "r") as f:
    print(f.read())
