from bs4 import BeautifulSoup
import requests

url = ("https://raw.githubusercontent.com/"
       "joelgrus/data/master/getting-data.html")

html = requests.get(url).text
soup = BeautifulSoup(html, 'html5lib')

print(html)
print(soup)

important_paragraphs = soup.find_all('p', class_='important')

spans_inside_divs = [span
        for div in soup.find_all('div')
        for span in div.find_all('span')]

print(important_paragraphs)
print(spans_inside_divs)