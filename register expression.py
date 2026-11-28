import re
text="python is a programming language"
result=re.search("python",text)
print(result)
print(result.group())
#important function
# re.search()#searching word
text="python is easy.i love python"
result=re.search("python",text)
#re.match#beginning of the text
text="python is easy.i love python"
result=re.match("python",text)
print(result.group())
#re.findall()#find all word returns as list
text="python is easy.python is powerful.python is powerful"
result=re.findall("python",text)
print(result)
#re.finditer#no of elements shows  iterative,
text="python is easy.python is powerful.python is powerful"
result=re.finditer("python",text)
for match in result:
    print(match.group())
#re.sub()#replace
text="ilove java programming"
result=re.sub("java","python",text)
print(result)
#re.split()#
text="i_  love_  python"
result=re.split("_",text)
print(result)