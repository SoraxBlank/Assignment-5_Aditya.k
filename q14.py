text = input("Enter some text: ")
with open("user_text.txt", "w") as f:
    f.write(text)

with open("user_text.txt", "r") as f:
    print("Saved in file:", f.read())
