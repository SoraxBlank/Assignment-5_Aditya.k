import os

folder = "demo_folder"
os.makedirs(folder, exist_ok=True)
for name in ["a.txt", "b.txt", "c.txt"]:
    with open(os.path.join(folder, name), "w") as f:
        f.write("demo")

print("Files in", folder)
for name in os.listdir(folder):
    print(name)
