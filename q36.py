with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

with open("sample.txt", "r") as f:
    words = f.read().replace(".", "").split()
longest = ""
for w in words:
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
print("Length:", len(longest))
