#student data
import csv
data=[
    ["name","age","grade"],
    ["arav",15,"A"],
    ["isha",16,"B"],
    ["rohan",15,"A"]
]
with open("student.csv","w",newline = '')as file:
    writer= csv.writer (file)
    writer.writerows(data)
with open("student.csv","r")as file:
    reader=csv.reader(file)
    for row in reader:
     print(row)
