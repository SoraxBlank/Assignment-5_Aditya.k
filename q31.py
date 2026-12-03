with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

vowels = "aeiouAEIOU"
count = 0
with open("sample.txt", "r") as f:
    data = f.read()
for ch in data:
    if ch in vowels:
        count += 1
print("Total vowels:", count)
