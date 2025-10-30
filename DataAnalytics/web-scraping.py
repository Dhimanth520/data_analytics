from urllib.request import urlopen
from bs4 import BeautifulSoup

# url = "http://books.toscrape.com/"
url = "https://quotes.toscrape.com/"
html = urlopen(url)
soup = BeautifulSoup(html, "html.parser")
all_links = soup.find_all("div",{"class":"quote"})
for block in all_links:
    quote = block.find("span", class_="text").get_text()
    author = block.find("small", class_="author").get_text()
    print(f"{quote} — {author}")
