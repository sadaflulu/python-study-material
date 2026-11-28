# import requests
# url="https://books.toscrape.com/"
# response=requests.get(url)
# print(response.status_code)
#200 means the request was succesfull
#the website sends its html content as response
#requests.get(url)send request
# html_content=response.text
# print(html_content)#next 4 line error verum json file illathond
# import json
# data=response.json()
# print(data)
# print(response.status_code)
# print(response.headers["content-type"])
# print(response.text[:500])

# from bs4 import BeautifulSoup
# url="https://books.toscrape.com/"#nxt 3 line verdhe kodthe flown vendi
# response=requests.get(url)
# print(response.status_code)
#check the response content
# print(response.headers["content-type"])
# #parse html using beautifulsoup
# soup=BeautifulSoup(response.text,"html.parser")
# print(soup.prettify()[:2000])

# books=soup.find_all("h3")
# for book in books:
#     print(book.a["title"])#full title name veraan vendi anger tag cheyyine

# prices=soup.find_all("p",class_="price_color")
# for price in prices:
#     print(price.text)

# instock=soup.find_all("p",class_="instock availability")
# for instocks in instock:
#     print(instocks.text.strip())

# books=soup.find_all("h3")
# for book in books:
#     print(book.a["title"])
#     print(book.a["href"])


# books=soup.find_all("h3")
# for book in books:
#     print(book.text)#text eyudhaan pattilla bcs full title name verula

# rating=soup.find_all("p",class_="star-rating")
# for rate in rating:
#     print(rate["class"][1])

#full code of  python
import requests#install from pip install request
from bs4 import BeautifulSoup#pip install beautifulsoup4
from urllib.parse import urljoin#internal python package
#website url
url="https://books.toscrape.com/"
#send request
response=requests.get(url)
#check response
print("status code:",response.status_code)
#parse html
soup=BeautifulSoup(response.text,"html.parser")
#find all book containers
books=soup.find_all("article",class_="product_pod")
#extract information
for book in books:
    #book name
    title=book.h3.a["title"]
    #book price
    price=book.find("p",class_="price_color")
    
    #availability
    availability=book.find("p",class_="instock availability").text.strip()
    #rating
    rating=book.find("p",class_="star-rating")["class"][1]
    #book link
    link=book.h3.a.get("href")
    full_link=urljoin(url,link)
    print("book name:",title)
    print("price:",price)
    print("availability:",availability)
    print("rating:",rating)
    print("book link:",full_link)
    print("_"*50)



