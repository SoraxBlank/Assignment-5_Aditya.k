import os

f = open("temp.txt", "w")
f.write("Temporary data for testing.\n")
f.write("This file will be deleted.\n")
f.close()

f = open("temp.txt", "r")
print(f.read())
f.close()
print("File closed:", f.closed)

os.remove("temp.txt")
print("File deleted:", not os.path.exists("temp.txt"))
