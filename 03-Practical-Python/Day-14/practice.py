import os

folder = "Python_Notes"

if not os.path.exists(folder):
    os.mkdir(folder)
    print("Folder created successfully!")
else:
    print("Folder already exists!")
