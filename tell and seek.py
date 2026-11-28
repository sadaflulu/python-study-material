file=open("student.txt","r")


data=file.read(6)
print(data)
print(file.tell())
file.seek(5)
file.close()
#clear it