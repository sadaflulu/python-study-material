import csv
try:
 with open("student.csv","r")as file:
     reader=csv.reader(file)
     for row in reader:
       print(row)
except FileNotFoundError:
   print("file not found")
else:
   print("file found")
finally:
   print("code running succesfully")