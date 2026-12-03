with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nFiles are useful in Python.\nPractice makes perfect.\n")

word = "python"
with open("sample.txt", "r") as f:
    data = f.read().lower().replace(".", "")
words = data.split()
print("The word", word, "appears", words.count(word), "times")
