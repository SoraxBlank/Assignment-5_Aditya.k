with open("demo.txt", "w") as f:
    f.write("First line\n")

with open("demo.txt", "w") as f:
    f.write("Second line\n")
print("After write mode:")
with open("demo.txt", "r") as f:
    print(f.read())

with open("demo.txt", "a") as f:
    f.write("Third line\n")
print("After append mode:")
with open("demo.txt", "r") as f:
    print(f.read())
