import csv

with open("marks.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Marks"])
    writer.writerow(["Sumit", 85])

with open("marks.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
