names = ["Aman", "Riya", "Karan", "Sneha", "Rahul"]
with open("students.txt", "w") as f:
    for name in names:
        f.write(name + "\n")

with open("students.txt", "r") as f:
    print(f.read())
