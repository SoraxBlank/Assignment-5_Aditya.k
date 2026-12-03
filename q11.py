with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!")

with open("welcome.txt", "r") as f:
    print(f.read())
