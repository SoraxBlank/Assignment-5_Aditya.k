with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")

with open("numbers.txt", "r") as f:
    lines = f.readlines()
print("Numbers stored:", len(lines))
print("First five:", [x.strip() for x in lines[:5]])
print("Last five:", [x.strip() for x in lines[-5:]])
