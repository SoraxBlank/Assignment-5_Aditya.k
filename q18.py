name = "Aman Sharma"
roll_no = 101
marks = 87

with open("student.txt", "w") as f:
    f.write("Name: " + name + "\n")
    f.write("Roll Number: " + str(roll_no) + "\n")
    f.write("Marks: " + str(marks) + "\n")

with open("student.txt", "r") as f:
    print(f.read())
