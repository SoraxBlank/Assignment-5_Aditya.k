f = open("write_demo.txt", "w")
print("Mode:", f.mode)
f.write("Written using write mode.\n")
f.close()

with open("write_demo.txt", "r") as f:
    print(f.read())
