from urllib.parse import urljoin

current = "https://books.toscrape.com/catalogue/page-1.html"
for href in ["page-2.html", "../index.html"]:
    print(urljoin(current, href))
