with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

search = "perfect"
with open("sample.txt", "r") as f:
    data = f.read().lower()
if search in data:
    print("The word", search, "exists in the file")
else:
    print("The word", search, "does not exist in the file")
