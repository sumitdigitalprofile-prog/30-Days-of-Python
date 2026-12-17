import shutil

with open("notes.txt", "w") as f:
    f.write("Python Day 15")

shutil.copy("notes.txt", "backup.txt")

print("Backup created successfully!")
