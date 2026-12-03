import os

folder = "new_folder"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Directory created:", folder)
else:
    print("Directory already exists:", folder)
