import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

data = []

for page in range(1, 51):  # 50 pages
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:
        title = book.h3.a["title"]

        price_text = book.select_one(".price_color").text
        price = price_text.replace("£", "").replace("Â", "").strip()

        availability = book.select_one(".availability").text.strip()

        data.append({
            "Title": title,
            "Price_GBP": float(price),
            "Availability": availability,
            "Page": page
        })

print(f"Total books scraped: {len(data)}")

df = pd.DataFrame(data)
df.to_csv("books_data_full.csv", index=False, encoding="utf-8")

print("✅ All pages scraped successfully!")
