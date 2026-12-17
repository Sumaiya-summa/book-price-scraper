import csv
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
url="https://books.toscrape.com/"
with open("books.csv","w",newline="",encoding="utf-8-sig") as file:
    writer=csv.writer(file)
    writer.writerow(["Title","Price(GBP)","Rating(out of 5)","Link of Image","Link of Page"])
    ratings={"One":1,"Two":2,"Three":3,"Four":4,"Five":5}
    while True:
         try:
             response=requests.get(url,timeout=8)
             response.raise_for_status()
         except requests.exceptions.RequestException as v:
             print("Error",v)
         except Exception as e:
             print("Error",e)
             break

         soup=BeautifulSoup(response.content,"html.parser")
         books=soup.find_all("article",class_="product_pod")
         for book in books:
            title=book.h3.a["title"]
            price=book.find("p",class_="price_color").text.strip().replace("Â","").replace("£","")
            price=float(price)
            rating=book.find("p",class_="star-rating")["class"][1]
            rating=ratings.get(rating)
            link_of_image=urljoin(url,book.find("div",class_="image_container").a.img["src"])
            link_of_page=urljoin(url,book.h3.a["href"])
            writer.writerow([title, price, rating, link_of_image, link_of_page])
         next_page=soup.find("li",class_="next")
         if next_page:
           new_link=next_page.a["href"]
           url=urljoin(url,new_link)
           time.sleep(1)
         else:
             break

        
           