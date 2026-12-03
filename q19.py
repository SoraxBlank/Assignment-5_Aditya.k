num = 7
with open("table.txt", "w") as f:
    for i in range(1, 11):
        f.write(str(num) + " x " + str(i) + " = " + str(num * i) + "\n")

with open("table.txt", "r") as f:
    print(f.read())
