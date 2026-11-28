# import re
# text="python is a programming language"
# result=re.search("python",text)
# print(result)
# print(result.group())
# #important function
# # re.search()#searching word
# text="python is easy.i love python"
# result=re.search("python",text)
# #re.match#beginning of the text
# text="python is easy.i love python"
# result=re.match("python",text)
# print(result.group())
# #re.findall()#find all word returns as list
# text="python is easy.python is powerful.python is powerful"
# result=re.findall("python",text)
# print(result)
# #re.finditer#no of elements shows  iterative,
# text="python is easy.python is powerful.python is powerful"
# result=re.finditer("python",text)
# for match in result:
#     print(match.group())
# #re.sub()#replace
# text="ilove java programming"
# result=re.sub("java","python",text)
# print(result)
# #re.split()#
# text="i_  love_  python"
# result=re.split("_  ",text)
# print(result)

#dot(.)---match any ONE character.
import re
# text ="cat cot c*t c9t cart"
# result=re.findall(r"c.t",text)
# print(result)

# text="cat\ndog"
# result=re.findall(r".",text)#.--Matches any single character except newline.
# print(result)

#^:start of the string.
# text="python is a powerful programming"
# result=re.findall(r"^python",text)
# print(result)

# text="I am learning python because it is easy to understand"
# result=re.findall(r"^python",text)
# print(result)

# #$-end of the string
# text="I am learning python"
# result=re.findall(r"python$",text)
# print(result)

# #[]-character class-edhakke digits venam ennuladh
# #{}exactly n occurence-ethre digits venam ennuladh
# mobile="9895045036"
# result=re.findall(r"^[0-9]{10}$",mobile)
# print(result)

#qstn
# text="i have 2 books and 5 pens"#ee sequencinn 2 and 5 mathram edkanam
# result=re.findall(r"[0-9]",text)
# print(result)

#qstn
text="my age is 25 and my brother's age is 30"
#out put-["25","30"]
result=re.findall(r"[0-9][0,9]",text)
print(result)
