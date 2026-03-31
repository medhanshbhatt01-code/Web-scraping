import requests
from bs4 import BeautifulSoup
import csv
import os

url = 'http://books.toscrape.com/catalogue/category/books/travel_2/index.html'
response = requests.get(url)

soup = BeautifulSoup(response.text , 'html.parser')

book = soup.find_all('article', class_= 'product_pod')

with open('mynew_filescraper2.csv', 'w', newline='' , encoding='utf-8') as p:

    writer = csv.writer(p)
    writer.writerow(['Book Title', 'Price' , 'Availabilty'])
    for books in book:
        title = books.h3.a['title'].strip()
        price = books.find('p' , class_= 'price_color').text.strip()
        availability = books.find('p', class_= 'instock availability').text.strip()

        print(title)
        print(price)
        print(availability)
        print("-"*50)

        writer.writerow([title,price,availability])









